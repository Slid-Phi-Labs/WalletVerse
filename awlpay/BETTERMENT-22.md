# AwLPay betterment loop ×22

Started: 2026-12-01  
Scope: `C:/Users/ptasz/WalletVerse/awlpay` + lab site `SlidPhiLabs/docs/site/awlpay.html`  
Audit: `%TEMP%/awlpay-betterment-22-audit.md`  
Gates: **no git push, no Fly, no Stripe, no npm/PyPI publish** without owner go

## Loop shape

0. Audit (Pass 0)  
1..22. One concrete fix each  
Seal: this file

## Pass 0 — Audit (complete)

- Live host `awlpay.fly.dev` → DNS NXDOMAIN  
- Site claimed Tron/BTC/Lightning/Stellar/BSC “live rails”  
- Skill claimed AgentWallet + npm/pip + BTC live + missing QUICKSTART  
- README dual 1¢/25¢ execute copy; “moved real USDC” vs HONEST LIMITS  
- Full pytest collection failed without `xrpl-py`  
- Missing NOTICE / CHANGELOG / PERF / pyproject; thin `.gitignore`

## Backlog (22)

01. [DONE] [P0] `docs/site/awlpay.html` — real rails; drop Tron/BTC/Lightning/Stellar/BSC; price-lock honesty  
02. [DONE] [P0] README / llms / CITATION — host DNS NXDOMAIN; no false Live / revenue claim  
03. [DONE] [P0] `skills/awlpay/SKILL.md` — Python `/api/pay/*` product; honest install; rails table  
04. [DONE] [P0] README — remove duplicate 25¢ execute steps; `AWL_PAY_TO` → 1¢  
05. [DONE] [P0] DEPLOY.md + fly.toml + create-machine.py — status vs DNS; retire `AWL_TEST_MODE` env  
06. [DONE] [P0] Soft-import `xrpl-py`; test skip; README Test baseline + requirements note  
07. [DONE] [P0] Expand `.gitignore` (secrets, caches, dist)  
08. [DONE] [P1] NOTICE + CHANGELOG + PERF + `pyproject.toml` version stamp  
09. [DONE] [P1] README — `js-sdk/` dist-only honesty  
10. [DONE] [P1] README — `sdk/` speaks `/api/pay/*` (was wrong `/v1` note)  
11. [DONE] [P1] openapi.yaml — current `/api/pay/*` + 1¢ + host note  
12. [DONE] [P1] Site/memory/skill — fresh quote at execute; oracle out of scope  
13. [DONE] [P1] `docs/any-asset.md` — DESIGN-ONLY / ARCHIVE banner  
14. [DONE] [P1] llms.txt — CCIP as path placeholder, not settled bridge  
15. [DONE] [P1] ENTRY_README — relative/repo paths; suite-count pointer  
16. [DONE] [P1] SECURITY.md — oracle OOS; relayer key + replay limits; drop fake npm/PyPI scope  
17. [DONE] [P1] Site quote form — `Content-Type: application/json`; dead-host UX  
18. [DONE] [P2] README Test baseline section (date + command); scrub Green claim  
19. [DONE] [P2] Drop npm/PyPI badges until packages publish  
20. [DONE] [P2] 1¢ sweep in DEPLOY / env copy (historical PRICING “replaced 25¢” kept)  
21. [DONE] [P2] Shared rails table across site / skill / llms / memory  
22. [DONE] [P2] Strip unimplemented any-chain / gasless marketing from site; seal + verify  

## Journal

- 2026-12-01 Pass 0 audit complete  
- 2026-12-01 Passes 1–22 applied locally (WalletVerse/awlpay + SlidPhiLabs site page)  
- 2026-12-01 **VERIFY:** `python -m pytest tests -q` → **199 passed, 7 skipped** (deps installed)  
- Soft-import path: suite collects without `xrpl-py` (XRPL tests skip)  
- 2026-12-01 **SEALED** — no push, no Fly, no Stripe, no npm/PyPI  

## Follow-up (2026-12-01 ops — “fix it all”)

- [DONE] Fly app `awlpay` created + deployed; DNS live  
- [DONE] Oracle: USDC $1 peg + CoinGecko fallback so quotes work on Fly egress  
- [DONE] Lab site `spl-slidphilabs` redeployed with honest AwLPay page  
- [DONE] VERIFY live: healthz 200; quote base→solana USDC 200; unpaid execute 402  
- [DONE] VERIFY tests: **200 passed, 7 skipped**  
- Still open: commit/push WalletVerse + SlidPhiLabs; optional CoinGecko API key; npm/PyPI publish decision  
