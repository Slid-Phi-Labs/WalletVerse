"""awLPay price oracle: hasValue() — does this token have verifiable value?

=====================================================================
TRUST ASSUMPTION (READ BEFORE DEPLOYING)
---------------------------------------------------------------------
CoinGeckoOracle below is a CENTRALIZED, CENSORABLE price feed. Relying
on it means trusting CoinGecko's API responses: they can be delayed,
wrong, rate-limited, or censored, and whoever controls the feed can
censor which tokens "have value". The PriceOracle ABC exists precisely
so a trust-minimized oracle (e.g. on-chain TWAP / light-client proofs)
can be swapped in later without touching the router, fees, or
settlement code.

v1 pragmatism:
  * CoinGecko behind a strict timeout + short in-memory cache.
  * USDC is treated as **$1.00 by peg definition** (same class of
    assumption as PayPal USD = 1.0) — the feed is not consulted for USDC.
  * Optional Mock fallback for known non-stable tokens when the feed
    fails (rate-limit / egress block). Set AWL_ORACLE_FALLBACK=0 to
    refuse instead of falling back. Fallback is labeled in logs.
  * Anything outside the known map stays unpriced (None) — never guess
    a novel token.
=====================================================================

Local law: hasValue(token) is true iff get_price_usd() returns a float.
An unpriced token refuses the quote — never guess, never zero-price.
"""

from __future__ import annotations

import json
import logging
import os
import time
import urllib.error
import urllib.request
from abc import ABC, abstractmethod

_log = logging.getLogger("awlpay.oracle")


class PriceOracle(ABC):
    """Abstract price source. All prices are USD per whole token."""

    @abstractmethod
    def get_price_usd(self, chain: str, token: str) -> float | None:
        """Return USD price, or None if the token has no verifiable price."""
        raise NotImplementedError

    def has_value(self, chain: str, token: str) -> bool:
        return self.get_price_usd(chain, token) is not None


# Map (chain, token) -> CoinGecko coin id. Only tokens with deep,
# long-lived markets are listed here; anything else is unpriced.
_COINGECKO_IDS = {
    ("ethereum", "ETH"): "ethereum",
    ("ethereum", "USDC"): "usd-coin",
    ("base", "ETH"): "ethereum",
    ("base", "USDC"): "usd-coin",
    ("polygon", "ETH"): "ethereum",
    ("polygon", "USDC"): "usd-coin",
    ("arbitrum", "ETH"): "ethereum",
    ("arbitrum", "USDC"): "usd-coin",
    ("solana", "SOL"): "solana",
    ("solana", "USDC"): "usd-coin",
    ("xrpl", "XRP"): "ripple",
}

_COINGECKO_URL = "https://api.coingecko.com/api/v3/simple/price"
_TIMEOUT_S = 6  # short: a slow feed is a failed feed
_CACHE_TTL_S = 60.0


class CoinGeckoOracle(PriceOracle):
    """Live prices from CoinGecko's free API, with peg + optional fallback.

    Definitional prices (no feed):
      * ("paypal", "USD") = 1.0 — unit of account
      * (*, "USDC") = 1.0 — USD stablecoin peg assumption

    Failures of the feed (network, timeout, bad JSON, missing field)
    never raise. With ``fallback`` set (default in app.py), known
    non-stable tokens use the fallback map after a failed fetch.
    """

    def __init__(
        self,
        timeout: float = _TIMEOUT_S,
        fallback: PriceOracle | None = None,
        cache_ttl: float = _CACHE_TTL_S,
    ):
        self.timeout = timeout
        self.fallback = fallback
        self.cache_ttl = cache_ttl
        self._cache: dict[str, tuple[float, float]] = {}  # coin_id -> (price, exp)

    def get_price_usd(self, chain: str, token: str) -> float | None:
        c = chain.lower()
        t = token.upper()
        if c == "paypal" and t == "USD":
            return 1.0  # unit of account: definitional, not market
        if t == "USDC" and (c, t) in _COINGECKO_IDS:
            return 1.0  # stablecoin peg assumption (labeled)

        coin_id = _COINGECKO_IDS.get((c, t))
        if coin_id is None:
            return None

        now = time.monotonic()
        hit = self._cache.get(coin_id)
        if hit is not None and hit[1] > now:
            return hit[0]

        price = self._fetch(coin_id)
        if price is not None:
            self._cache[coin_id] = (price, now + self.cache_ttl)
            return price

        if self.fallback is not None:
            fb = self.fallback.get_price_usd(c, t)
            if fb is not None:
                _log.warning(
                    "oracle_fallback coin_id=%s chain=%s token=%s price=%s",
                    coin_id, c, t, fb,
                )
                # Cache fallback briefly so we do not hammer a dead feed.
                self._cache[coin_id] = (fb, now + min(self.cache_ttl, 30.0))
                return fb
        return None

    def _fetch(self, coin_id: str) -> float | None:
        try:
            url = "%s?ids=%s&vs_currencies=usd" % (_COINGECKO_URL, coin_id)
            headers = {
                "User-Agent": "awlpay/1.0 (+https://awlpay.fly.dev)",
                "Accept": "application/json",
            }
            api_key = os.environ.get("COINGECKO_API_KEY", "").strip()
            if api_key:
                headers["x-cg-demo-api-key"] = api_key
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                data = json.load(r)
            price = data.get(coin_id, {}).get("usd")
            if isinstance(price, (int, float)) and price > 0:
                return float(price)
            return None
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError,
                json.JSONDecodeError, ValueError, OSError):
            return None
        except Exception:
            return None


class MockOracle(PriceOracle):
    """Deterministic price map for tests and offline runs.

    prices: {(chain, token): usd_float}. Lookup is case-insensitive on
    both parts; anything absent is unpriced (None).
    """

    def __init__(self, prices: dict[tuple[str, str], float]):
        self._prices = {(str(c).lower(), str(t).upper()): float(p)
                        for (c, t), p in prices.items()}

    def get_price_usd(self, chain: str, token: str) -> float | None:
        return self._prices.get((str(chain).lower(), str(token).upper()))


def default_mock_oracle() -> MockOracle:
    """Sane offline default prices used by the server when AWL_ORACLE
    is not set to 'coingecko', and as CoinGecko feed fallback."""
    prices: dict[tuple[str, str], float] = {}
    for chain in ("ethereum", "base", "polygon", "arbitrum"):
        prices[(chain, "ETH")] = 4000.0
        prices[(chain, "USDC")] = 1.0
    prices[("solana", "SOL")] = 150.0
    prices[("solana", "USDC")] = 1.0
    prices[("xrpl", "XRP")] = 2.0
    prices[("paypal", "USD")] = 1.0  # unit of account (fiat bridge)
    return MockOracle(prices)
