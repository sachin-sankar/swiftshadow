"""Optional authenticated residential fallback for Swiftshadow."""

from __future__ import annotations

import os
import secrets
from swiftshadow.classes import ProxyInterface


def build_proxy302_url(
    country: str = "us",
    protocol: str = "http",
    session_minutes: int = 10,
) -> str:
    """Build a Proxy302 HTTP (2222) or SOCKS5 (3333) sticky-session URL from env vars."""
    user = os.getenv("PROXY302_USER", "").strip()
    password = os.getenv("PROXY302_PASS", "").strip()
    if not user or not password:
        raise RuntimeError(
            "Set PROXY302_USER and PROXY302_PASS before enabling residential fallback."
        )

    port = 3333 if protocol == "socks5" else 2222
    scheme = "socks5" if protocol == "socks5" else "http"
    session_id = f"ss{secrets.token_hex(4)}"
    auth_user = (
        f"{user}-zone-custom-country-{country.lower()}"
        f"-session-{session_id}-sessTime-{session_minutes}"
    )
    return f"{scheme}://{auth_user}:{password}@proxy.proxy302.com:{port}"


def get_proxy_with_fallback(country: str = "US") -> str:
    """Try free Swiftshadow pools first; fall back to Proxy302 if no working free IP exists."""
    try:
        pool = ProxyInterface(countries=[country.upper()], protocol="http", maxProxies=5)
        return pool.get().as_string()
    except ValueError:
        return build_proxy302_url(country=country.lower())


if __name__ == "__main__":
    print(get_proxy_with_fallback("US"))
