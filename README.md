# WalletVerse

The Wallet of the Slid Phi machine: value in and out for agents —
any chain, any token, metered to the unit. If the money doesn't
verify, the wallet refuses.

| Part | Path | What it is |
|---|---|---|
| awlpay | `awlpay/` | Any chain, any token with verifiable value. Anything-to-anything conversion, or refuse. |
| agenTill | `agenTill/` | Turn any online product into a storefront AI agents can buy from — payment built in. |
| alexa-pay-mcp | `alexa-pay-mcp/` | An Alexa+ agent's wallet: self-hosted MCP server for x402 payments. |
| computepay | `computepay/` | AI & agent usage billing: meter tokens/API/GPU, attribute cost, Stripe, dashboard. |

## Tests

Per part (no root gate yet): `agenTill/` — `node --test tests/*.test.js`;
`alexa-pay-mcp/` and `awlpay/` — `python -m pytest`; `computepay/` has no
tracked tests yet (scaffold).

## Provenance

Fused from four repos with full history preserved (merge commits, not
squashes), all from `main`.

## Licenses

Mixed: each subdirectory keeps its own `LICENSE` and terms, which
govern that subdirectory. Nothing here is relicensed by the merge.

Public — each subdirectory keeps its own LICENSE and terms, which govern that subdirectory.
