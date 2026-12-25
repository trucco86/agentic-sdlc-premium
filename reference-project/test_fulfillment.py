"""CL-001 contract checks; versioned before implementation."""
import json
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def run():
    server = subprocess.Popen(["java", "reference-project/CheckoutDemo.java", "--serve", "0"],
                              cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    checks = 0
    try:
        line = server.stdout.readline().strip()
        assert line.startswith("Checkout Lab: http://127.0.0.1:"), line
        url = line.split(" ", 2)[2]

        def request(path, fields=None):
            data = urllib.parse.urlencode(fields).encode() if fields is not None else None
            try:
                response = urllib.request.urlopen(urllib.request.Request(url + path, data=data), timeout=5)
            except urllib.error.HTTPError as error:
                response = error
            with response:
                return response.status, json.load(response)

        def check(condition, name):
            nonlocal checks
            assert condition, name
            checks += 1
            print("PASS", name)

        code, options = request("/api/fulfillment")
        check(code == 200 and sorted(options, key=lambda x: x["code"]) ==
              [{"code": "delivery", "cents": 1290}, {"code": "pickup", "cents": 0}], "AC-01 server fulfillment choices")
        base = dict(key="fulfillment-1", sku="headphones", quantity="2", outcome="approved")
        code, pickup = request("/api/checkout", {**base, "fulfillment": "pickup"})
        check(code == 200 and pickup["cents"] == 29980 and pickup["deliveryCents"] == 0 and pickup["fulfillment"] == "pickup", "AC-02 pickup total")
        code, delivery = request("/api/checkout", {**base, "key": "fulfillment-2", "fulfillment": "delivery"})
        check(code == 200 and delivery["cents"] == 31270 and delivery["deliveryCents"] == 1290 and delivery["fulfillment"] == "delivery", "AC-02 delivery total")
        code, replay = request("/api/checkout", {**base, "key": "fulfillment-2", "fulfillment": "delivery", "outcome": "declined"})
        check(code == 200 and replay == delivery and replay["orderCount"] == 2, "AC-03 retry keeps original")
        check(request("/api/checkout", {**base, "key": "fulfillment-2", "fulfillment": "pickup"})[0] == 409, "AC-03 fulfillment conflict")
        check(request("/api/checkout", {**base, "key": "bad-1", "fulfillment": "express"})[0] == 400, "AC-04 unknown method rejected")
        check(request("/api/checkout", {**base, "key": "bad-2", "fulfillment": "delivery", "deliveryCents": "0"})[0] == 400, "AC-04 client fee rejected")
        code, legacy = request("/api/checkout", {**base, "key": "legacy"})
        check(code == 200 and legacy["fulfillment"] == "pickup" and legacy["deliveryCents"] == 0 and legacy["cents"] == 29980 and legacy["orderCount"] == 3, "AC-02 legacy default and AC-04 no extra records")
        print("Fulfillment checks passed:", checks)
    finally:
        server.terminate()
        try:
            server.wait(timeout=5)
        except subprocess.TimeoutExpired:
            server.kill()
            server.wait()

if __name__ == "__main__":
    run()
