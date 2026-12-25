# CL-002 | Evidências do ciclo de engenharia / Engineering evidence replay
Draft, local lab only. Show a real recorded change before teaching the layers. No new agent runtime or release authorization.
- AC-01: Show a separate, expandable engineering history with the actual checkout loading change, scope acceptance and protected-path rejection, CI result and release still pending. Clearly label replay, not live model activity.
- AC-02: Link the exact GitHub candidate commit f3405b1e214f2210f93d0a2271edde18ab9c8e03 and verified CI run 50954254927. Link PR #39 for full evidence. Links do not trigger requests automatically.
- AC-03: Localize all explanatory text PT/EN with the existing language toggle; retain expansion state and checkout flow.
- AC-04: Desktop and mobile no horizontal overflow, no JS errors; existing tests unchanged and passing.
Implementation allowlist: web/index.html, web/app.js, web/style.css. No external calls, fake execution, payment integration, production changes, or modifying tests during implementation. Reviewer and publication remain separate.
