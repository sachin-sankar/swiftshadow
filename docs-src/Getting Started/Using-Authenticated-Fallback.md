# Using an Authenticated Residential Fallback

Swiftshadow fetches free public proxies out of the box. For workloads where free lists
experience high timeout rates or `403` blocks, you can catch `ValueError` (or upstream HTTP
failures) and transparently fall back to a pay-as-you-go residential endpoint configured via
environment variables.

## Quick Setup

```bash
export PROXY302_USER="YOUR_USER"
export PROXY302_PASS="YOUR_PASS"
export PROXY302_COUNTRY="us"
```

Use HTTP (`2222`) or SOCKS5 (`3333`) with sticky-session parameters on `proxy.proxy302.com`:

```python
import os
from swiftshadow.classes import ProxyInterface

def resolve_proxy_url(country: str = "us") -> str:
    try:
        pool = ProxyInterface(countries=[country.upper()], protocol="http", maxProxies=5)
        return pool.get().as_string()
    except ValueError:
        user = os.environ["PROXY302_USER"]
        password = os.environ["PROXY302_PASS"]
        cc = os.getenv("PROXY302_COUNTRY", country).lower()
        return f"http://{user}-zone-custom-country-{cc}:{password}@proxy.proxy302.com:2222"
```

See `examples/proxy302_fallback.py` for a runnable example including sticky sessions.
