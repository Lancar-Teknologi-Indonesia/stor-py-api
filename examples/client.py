"""
Stor Files API Client — shared helper for all examples
"""
import os
import sys
import requests

API_URL = os.environ.get("STOR_API_URL", "https://api.stor.co.id")
API_KEY = os.environ.get("STOR_API_KEY", "")

if not API_KEY:
    print("Set STOR_API_KEY env var (e.g. sk_your-api-key)")
    sys.exit(1)

SESSION = requests.Session()
SESSION.headers.update({
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
})


def api(method, path, **kwargs):
    """
    Make an authenticated API request.

    Args:
        method: HTTP method (GET, POST, PATCH, DELETE)
        path: API path (e.g. /v1/user)
        **kwargs: passed to requests

    Returns:
        dict: JSON response

    Raises:
        Exception: on non-2xx responses
    """
    url = f"{API_URL}{path}"
    resp = SESSION.request(method, url, **kwargs)

    if not resp.ok:
        raise Exception(f"{resp.status_code} {resp.reason}: {resp.text}")

    if resp.headers.get("content-type", "").startswith("application/json"):
        return resp.json()
    return resp.text
