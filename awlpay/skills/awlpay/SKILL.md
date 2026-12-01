---
name: awlpay
description: Agent payment quotes and x402-gated execute for Slid Phi Labs AwLPay. Use when an agent needs a priced USDC path across ethereum/base/polygon/arbitrum/solana, a sandbox PayPal fiat bridge, or integer-cent fee math.
version: 1.1.0
metadata:
  author: Slid Phi Labs
  repo: https://github.com/ceedot-rock/WalletVerse/tree/main/awlpay
---

# AwLPay

Python ASGI product in `WalletVerse/awlpay`: free `POST /api/pay/quote`,
x402-gated `POST /api/pay/execute` (1¢ route toll), Ed25519-signed receipts,
integer-cent FeeManager law in `spec/`.

## Install (honest)

There is **no** public `npm install awlpay` / `pip install awlpay` product
package from this tree as of 2026-12-01. Clone and run locally:

```bash
git clone https://github.com/ceedot-rock/WalletVerse.git
cd WalletVerse/awlpay
pip install -r server/requirements.txt
export AWL_RELAYER_KEY=$(python -c "from nacl.signing import SigningKey; print(SigningKey.generate().encode().hex())")
uvicorn server.app:app --host 127.0.0.1 --port 8899
```

TypeScript client: private package `@awlpay/sdk` under `sdk/` (speaks
`/api/pay/*`). `js-sdk/dist` is legacy AgentWallet binaries without sources
in-tree — do not treat it as the product SDK.

## Quickstart

```bash
curl -X POST http://127.0.0.1:8899/api/pay/quote \
  -H 'Content-Type: application/json' \
  -d '{"from_chain":"base","from_token":"USDC","to_chain":"solana","to_token":"USDC","amount_cents":10000}'
```

Execute requires a real x402 `X-PAYMENT` proof (or `AWL_LOCAL_DEV=1` +
`X-Test-Payment: ok` for local mock only — loud warning).

## Rails

| Rail | Asset | Posture |
|------|-------|---------|
| ethereum / base / polygon / arbitrum | USDC (+ ETH as wired) | conversion graph; settlement testnet-first; mainnet settlement hard-refused |
| solana | USDC (+ SOL as wired) | same; Solana x402 advertised only when `AWL_PAY_TO_SOL` set |
| PayPal | USD ↔ USDC | **sandbox-only** (production endpoint hard-refused) |
| XRPL | XRP | testnet helpers; optional dep `xrpl-py` |
| Tron / BTC / Lightning / Stellar / BSC | — | **not** product rails |

## Pricing

| Tier | Price |
|------|-------|
| Free | 0.5% per transaction, no fixed fee |
| Pro | $39/mo — 0% under cap ($30k volume or 500 txs/mo), overage → Free |
| L33t | $799/mo unlimited (fair-use ~127,669 txs/mo) |
| Route toll | **1¢** USDC per `/execute` (`ROUTE_PRICE_CENTS`) |

## Honesty

- Quotes are **fresh at execute** — no stored quote_id / lock TTL.
- Oracle / feed manipulation is **out of scope** of the price guarantee.
- Live API: https://awlpay.fly.dev (`/healthz`, `/api/pay/quote`).
- Integer-exact fee math is real; bridge hops labeled `ccip` are path placeholders until an adapter settles them.

## Links

- Source: https://github.com/ceedot-rock/WalletVerse/tree/main/awlpay
- Lab page: https://www.slidphilabs.com/awlpay
