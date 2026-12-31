import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.net.InetSocketAddress;
import java.net.URLDecoder;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.HashMap;
import java.util.Map;
import java.util.concurrent.Executors;

// Synthetic, in-memory checkout. No real payment or agent calls.
class CheckoutDemo {
    record Receipt(String key, long cents, String status) {}
    record Stored(Receipt receipt, String fingerprint) {}
    record Product(String sku, long cents) {}
    static final Map<String, Product> CATALOG = Map.of(
        "headphones", new Product("headphones", 14990),
        "keyboard", new Product("keyboard", 21990),
        "mouse", new Product("mouse", 8990)
    );
    static final Map<String, Long> FULFILLMENT = Map.of("pickup", 0L, "delivery", 1290L);
    static final class Conflict extends IllegalArgumentException {}

    static final class Checkout {
        private final Map<String, Stored> orders = new HashMap<>();

        synchronized Receipt pay(String key, long cents, boolean approved) {
            return pay(key, cents, approved, Long.toString(cents));
        }

        synchronized Receipt pay(String key, long cents, boolean approved, String fingerprint) {
            if (key == null || !key.matches("[A-Za-z0-9_-]{1,80}") || cents <= 0) {
                throw new IllegalArgumentException("Invalid checkout request");
            }
            var previous = orders.get(key);
            if (previous != null) {
                if (previous.receipt().cents() != cents || !previous.fingerprint().equals(fingerprint)) {
                    throw new Conflict();
                }
                return previous.receipt();
            }
            var receipt = new Receipt(key, cents, approved ? "APPROVED" : "DECLINED");
            orders.put(key, new Stored(receipt, fingerprint));
            return receipt;
        }

        synchronized int count() { return orders.size(); }
    }

    static int checks;
    static void check(boolean condition, String label) {
        if (!condition) throw new AssertionError(label);
        checks++;
        System.out.println("PASS " + label);
    }
    static void rejects(Runnable operation, String label) {
        try {
            operation.run();
            throw new AssertionError(label);
        } catch (IllegalArgumentException expected) {
            check(true, label);
        }
    }
    static void test() {
        var checkout = new Checkout();
        var paid = checkout.pay("demo-1", 2500, true);
        check(paid.status().equals("APPROVED"), "approved payment");
        check(checkout.pay("demo-1", 2500, false).equals(paid), "retry returns original result");
        check(checkout.count() == 1, "retry does not create another order");
        rejects(() -> checkout.pay("demo-1", 2600, true), "same key different amount rejected");
        check(checkout.count() == 1, "conflict leaves state unchanged");
        var declined = checkout.pay("demo-2", 1000, false);
        check(declined.status().equals("DECLINED"), "declined payment");
        check(checkout.pay("demo-2", 1000, true).equals(declined), "declined retry remains declined");
        rejects(() -> checkout.pay("demo-3", 0, true), "non-positive amount rejected");
        rejects(() -> checkout.pay("", 1000, true), "empty key rejected");
        check(checkout.count() == 2, "invalid requests leave state unchanged");
        var sku = checkout.pay("demo-4", 1000, true, "sku-a:1");
        check(sku.status().equals("APPROVED"), "fingerprinted purchase");
        rejects(() -> checkout.pay("demo-4", 1000, true, "sku-b:1"), "same price different cart rejected");
        System.out.println("Checks passed: " + checks);
    }

    static void reply(HttpExchange x, int status, String type, String body) throws IOException {
        byte[] data = body.getBytes(StandardCharsets.UTF_8);
        x.getResponseHeaders().set("Content-Type", type + "; charset=utf-8");
        x.getResponseHeaders().set("Cache-Control", "no-store");
        x.getResponseHeaders().set("X-Content-Type-Options", "nosniff");
        x.getResponseHeaders().set("Content-Security-Policy",
            "default-src 'none'; script-src 'self'; style-src 'self'; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'");
        x.sendResponseHeaders(status, data.length);
        try (var out = x.getResponseBody()) { out.write(data); }
    }

    static void error(HttpExchange x, int status, String code) throws IOException {
        reply(x, status, "application/json", "{\"error\":\"" + code + "\"}");
    }

    static Map<String,String> form(HttpExchange x) throws IOException {
        byte[] raw = x.getRequestBody().readNBytes(1025);
        if (raw.length > 1024) throw new IllegalArgumentException();
        var map = new HashMap<String,String>();
        for (String pair : new String(raw, StandardCharsets.UTF_8).split("&")) {
            String[] parts = pair.split("=", 2);
            if (parts.length != 2) throw new IllegalArgumentException();
            String key = URLDecoder.decode(parts[0], StandardCharsets.UTF_8);
            String val = URLDecoder.decode(parts[1], StandardCharsets.UTF_8);
            if (map.putIfAbsent(key, val) != null) throw new IllegalArgumentException();
        }
        return map;
    }

    static void serve(int port) throws IOException {
        var checkout = new Checkout();
        var server = HttpServer.create(new InetSocketAddress("127.0.0.1", port), 0);
        var root = Path.of("reference-project", "web");
        var assets = Map.of("/", "index.html", "/app.js", "app.js", "/style.css", "style.css");
        server.createContext("/", x -> {
            try (x) {
                String path = x.getRequestURI().getPath();
                String method = x.getRequestMethod();
                String expectedHost = "127.0.0.1:" + server.getAddress().getPort();
                String origin = x.getRequestHeaders().getFirst("Origin");
                if (!expectedHost.equals(x.getRequestHeaders().getFirst("Host")) ||
                    (origin != null && !origin.equals("http://" + expectedHost))) {
                    error(x, 403, "FORBIDDEN_ORIGIN"); return;
                }
                if (assets.containsKey(path)) {
                    if (!method.equals("GET")) { error(x, 405, "METHOD_NOT_ALLOWED"); return; }
                    var file = assets.get(path);
                    String type = file.endsWith(".js") ? "text/javascript" :
                        file.endsWith(".css") ? "text/css" : "text/html";
                    reply(x, 200, type, Files.readString(root.resolve(file))); return;
                }
                if (path.equals("/api/catalog") && method.equals("GET")) {
                    reply(x, 200, "application/json", "[" +
                        CATALOG.values().stream().sorted(java.util.Comparator.comparing(Product::sku))
                            .map(p -> "{\"sku\":\"" + p.sku() + "\",\"cents\":" + p.cents() + "}")
                            .collect(java.util.stream.Collectors.joining(",")) + "]"); return;
                }
                if (path.equals("/api/fulfillment") && method.equals("GET")) {
                    reply(x, 200, "application/json", "[" +
                        FULFILLMENT.entrySet().stream().sorted(Map.Entry.comparingByKey())
                            .map(e -> "{\"code\":\"" + e.getKey() + "\",\"cents\":" + e.getValue() + "}")
                            .collect(java.util.stream.Collectors.joining(",")) + "]"); return;
                }
                if (path.equals("/api/checkout") && method.equals("POST")) {
                    String type = x.getRequestHeaders().getFirst("Content-Type");
                    if (type == null || !type.split(";", 2)[0].trim().equalsIgnoreCase("application/x-www-form-urlencoded")) {
                        error(x, 415, "UNSUPPORTED_MEDIA_TYPE"); return;
                    }
                    try {
                        var values = form(x);
                        if (!values.keySet().equals(java.util.Set.of("key", "sku", "quantity", "outcome")) &&
                            !values.keySet().equals(java.util.Set.of("key", "sku", "quantity", "outcome", "fulfillment"))) {
                            throw new IllegalArgumentException();
                        }
                        var product = CATALOG.get(values.get("sku"));
                        int qty = Integer.parseInt(values.get("quantity"));
                        String outcome = values.get("outcome");
                        String fulfillment = values.getOrDefault("fulfillment", "pickup");
                        Long deliveryCents = FULFILLMENT.get(fulfillment);
                        if (product == null || deliveryCents == null || qty < 1 || qty > 5 ||
                            !java.util.Set.of("approved", "declined").contains(outcome)) {
                            throw new IllegalArgumentException();
                        }
                        var receipt = checkout.pay(values.get("key"), product.cents() * qty + deliveryCents,
                            outcome.equals("approved"), product.sku() + ":" + qty + ":" + fulfillment);
                        reply(x, 200, "application/json", "{\"key\":\"" + receipt.key() +
                            "\",\"cents\":" + receipt.cents() + ",\"fulfillment\":\"" + fulfillment +
                            "\",\"deliveryCents\":" + deliveryCents + ",\"status\":\"" + receipt.status() +
                            "\",\"orderCount\":" + checkout.count() + "}");
                    } catch (Conflict e) { error(x, 409, "IDEMPOTENCY_CONFLICT"); }
                    catch (IllegalArgumentException e) { error(x, 400, "INVALID_CHECKOUT"); }
                    return;
                }
                if (path.equals("/api/catalog") || path.equals("/api/fulfillment") || path.equals("/api/checkout")) {
                    error(x, 405, "METHOD_NOT_ALLOWED"); return;
                }
                error(x, 404, "NOT_FOUND");
            }
        });
        server.setExecutor(Executors.newFixedThreadPool(4));
        server.start();
        System.out.println("Checkout Lab: http://127.0.0.1:" + server.getAddress().getPort());
    }

    public static void main(String[] args) throws IOException {
        if (args.length == 1 && args[0].equals("--test")) { test(); return; }
        if (args.length >= 1 && args[0].equals("--serve")) {
            serve(args.length == 2 ? Integer.parseInt(args[1]) : 8080);
            return;
        }
        var checkout = new Checkout();
        System.out.println("Synthetic checkout / baseline only");
        System.out.println(checkout.pay("order-1", 2500, true));
        System.out.println("Retry: " + checkout.pay("order-1", 2500, false));
        System.out.println("Orders: " + checkout.count());
    }
}
