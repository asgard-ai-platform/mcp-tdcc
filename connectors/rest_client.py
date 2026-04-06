"""REST API connector for TDCC OpenData (GET-only, no auth)."""

import time
import requests
from config.settings import get_headers, get_url


class TDCCAPIError(Exception):
    """Custom exception for TDCC API errors."""

    def __init__(self, status_code: int, message: str, endpoint: str = ""):
        self.status_code = status_code
        self.message = message
        self.endpoint = endpoint
        super().__init__(f"[{status_code}] {endpoint}: {message}")


def api_get(
    endpoint_key: str,
    retries: int = 3,
    timeout: int = 60,
) -> list:
    """Fetch data from a TDCC OpenData endpoint.

    All TDCC endpoints are GET-only, return JSON arrays, and require no parameters.

    Args:
        endpoint_key: Key from ENDPOINTS dict (e.g., "1-1", "2-22").
        retries: Number of retry attempts for transient errors.
        timeout: Request timeout in seconds.

    Returns:
        List of dicts from the JSON response.

    Raises:
        TDCCAPIError: On HTTP errors after all retries.
    """
    url = get_url(endpoint_key)
    headers = get_headers()

    for attempt in range(retries):
        try:
            response = requests.get(url, headers=headers, timeout=timeout)

            if response.status_code >= 400:
                raise TDCCAPIError(
                    status_code=response.status_code,
                    message=response.text[:500],
                    endpoint=endpoint_key,
                )

            data = response.json()
            # TDCC API returns BOM (\ufeff) prefix in some field names; strip it.
            if isinstance(data, list) and data:
                data = [
                    {k.lstrip("\ufeff"): v for k, v in row.items()}
                    if isinstance(row, dict) else row
                    for row in data
                ]
            return data

        except (requests.exceptions.Timeout, requests.exceptions.ConnectionError):
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
            else:
                raise TDCCAPIError(
                    status_code=0,
                    message="Request failed after all retries (timeout/connection error)",
                    endpoint=endpoint_key,
                )
