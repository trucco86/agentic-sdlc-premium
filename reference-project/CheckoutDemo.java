import java.util.HashMap;
import java.util.Map;

// Synthetic, in-memory checkout. No real payment or agent calls.
class CheckoutDemo {
    record Receipt(String key, long cents, String status) {}

    static final class Checkout {
        private final Map<String, Receipt> orders = new HashMap<>();

        synchronized Receipt pay(String key, long cents, boolean approved) {
            if (key == null || key.isBlank() || cents <= 0) {
                throw new IllegalArgumentException("Invalid checkout request");
            }
            var previous = orders.get(key);
            if (previous != null) {
                if (previous.cents() != cents) {
                    throw new IllegalArgumentException("Idempotency conflict");
                }
                return previous;
            }
            var receipt = new Receipt(key, cents, approved ? "APPROVED" : "DECLINED");
            orders.put(key, receipt);
            return receipt;
        }

        synchronized int count() {
            return orders.size();
        }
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
        System.out.println("Checks passed: " + checks);
    }

    public static void main(String[] args) {
        if (args.length == 1 && args[0].equals("--test")) {
            test();
            return;
        }
        var checkout = new Checkout();
        System.out.println("Synthetic checkout / baseline only");
        System.out.println(checkout.pay("order-1", 2500, true));
        System.out.println("Retry: " + checkout.pay("order-1", 2500, false));
        System.out.println("Orders: " + checkout.count());
    }
}
