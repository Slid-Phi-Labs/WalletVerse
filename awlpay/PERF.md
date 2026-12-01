# PERF — AwLPay

Measured on the pricing workstream VM (2026-09-28): 2 vCPU, CPython 3.12,
MockOracle. Full write-up: `PRICING.md`.

| Path | Wall / call | n |
|---|---|---|
| `build_quote` | 41.87 µs | 2000 |
| `router.find_path` (typical 3-hop) | 29.59 µs | 2000 |
| `execute_quote` (fee + Ed25519) | 181.52 µs | 1000 |
| Full quote + sign (modeled ×10 safety) | 2.23 ms | — |

Route toll floor **1¢** is dominated by Base RPC verification cost assumptions,
not Python compute. Re-measure before changing `ROUTE_PRICE_CENTS`.
