"""Run from repository root: python reference-project/test_checkout.py."""
import concurrent.futures
import json
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERVER = ["java", "reference-project/CheckoutDemo.java", "--serve", "0"]


def run():
    server = subprocess.Popen(SERVER, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    checks = 0
    try:
        line = server.stdout.readline().strip()
        assert line.startswith("Checkout Lab: http://127.0.0.1:"), line
        url = line.split(" ", 2)[2]

        def req(path, fields=None, headers=None):
            data = urllib.parse.urlencode(fields).encode() if fields is not None else None
            request = urllib.request.Request(url + path, data=data, headers=headers or {})
            try:
                response = urllib.request.urlopen(request, timeout=5)
            except urllib.error.HTTPError as error:
                response = error
            with response:
                return response.status, json.load(response)

        def check(condition, name):
            nonlocal checks
            assert condition, name
            checks += 1
            print("PASS", name)

        code, catalog = req("/api/catalog")
        check(code == 200 and len(catalog) == 3, "catalog available")
        base = dict(key="test-1", sku="headphones", quantity="2", outcome="approved")
        code, receipt = req("/api/checkout", base)
        check(code == 200 and receipt["cents"] == 29980 and receipt["status"] == "APPROVED", "server-owned price")
        code, retry = req("/api/checkout", {**base, "outcome": "declined"})
        check(code == 200 and retry == receipt and retry["orderCount"] == 1, "retry unchanged")
        check(req("/api/checkout", {**base, "quantity": "3"})[0] == 409, "conflict rejected")
        check(req("/api/checkout", {**base, "sku": "unknown"})[0] == 400, "unknown sku")
        check(req("/api/checkout", {**base, "quantity": "-1"})[0] == 400, "invalid quantity")
        check(req("/api/checkout", {**base, "cents": "1"})[0] == 400, "client price rejected")
        check(req("/api/checkout", {**base, "key": "bad key"})[0] == 400, "invalid key")
        check(req("/api/checkout", base, {"Origin": "https://example.invalid"})[0] == 403, "cross-origin rejected")
        check(req("/api/checkout", base, {"Content-Type": "text/plain"})[0] == 415, "unsupported media type")
        check(req("/api/checkout")[0] == 405, "method rejected")
        code, declined = req("/api/checkout", {**base, "key": "test-2", "outcome": "declined"})
        check(code == 200 and declined["status"] == "DECLINED" and declined["orderCount"] == 2, "declined response")
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as executor:
            results = list(executor.map(lambda _: req("/api/checkout", {**base, "key": "test-concurrent"}), range(16)))
        check(all(code == 200 and result["orderCount"] == 3 for code, result in results), "16 concurrent retries create one record")
        print(f"HTTP checks passed: {checks}")
    finally:
        server.terminate()
        try:
            server.wait(timeout=5)
        except subprocess.TimeoutExpired:
            server.kill()
            server.wait()


if __name__ == "__main__":
    run()
