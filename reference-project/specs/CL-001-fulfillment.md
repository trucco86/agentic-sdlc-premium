# CL-001 | Entrega ou retirada / Delivery or pickup

Status: draft; fictional local lab. Feature spec established before changing application code.

## Intent / Intenção

Como comprador, quero escolher entrega ou retirada e conhecer o total antes de confirmar.
As a buyer, choose delivery or pickup and know the total before checkout.

## Contract / Contrato

- AC-01: GET /api/fulfillment returns exactly pickup (0 cents) and delivery (1290 cents), with `code` and `cents` fields; fixed synthetic BRL fees.
- AC-02: POST /api/checkout accepts optional `fulfillment` (pickup default for older clients, or delivery); use only server-defined fee and product price; respond with `fulfillment`, `deliveryCents`, total `cents`, and existing receipt fields.
- AC-03: Same key and same SKU, quantity and fulfillment returns same payment result without another record; a different fulfillment with the same key returns HTTP 409.
- AC-04: Unknown fulfillment or client-supplied deliveryCents returns HTTP 400 without recording a purchase.
- AC-05: UI presents localized PT/EN choices, fee and total from server catalog/fulfillment data; delivery and pickup are reflected in actual API evidence. Default pickup, language toggle preserves chosen method. Existing purchase/retry/conflict features continue working.

## Non-goals / Fora do escopo

No real carrier, geolocation, address, tax calculation, payment, persistence or distributed idempotency. No new dependency, credential or network connection. Retain loopback binding and existing safeguards.

## Execution boundaries / Limites

Allowed implementation paths: CheckoutDemo.java, web/index.html, web/app.js and web/style.css. No change to specs, acceptance checks, existing tests, permissions or deployment workflow during implementation. Stop and escalate if contract cannot be satisfied without scope changes. Existing checks plus acceptance checks must run independently of application logic; an author is not an independent reviewer.

## Evidence / Evidência

Run acceptance checks before coding (expected failure with baseline), after coding (pass) and existing regression suite. CI executes the same checks, including desktop/mobile PT/EN browser flow. Record immutable pre-implementation commit and exact candidate SHA. A human reviewer must still approve new instructional content, and policy protection outside this draft is required for production.
