#!/usr/bin/env python3
"""Test TDCC API connection.

Verifies that the TDCC OpenData API is reachable and returning valid data.

Usage:
    python scripts/auth/test_connection.py
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from config.settings import BASE_URL, get_url


def check_connection():
    """Test API connectivity with a simple request."""
    import requests

    print(f"\nTesting connection to {BASE_URL}...")

    try:
        url = get_url("1-1")
        response = requests.get(
            url,
            headers={"Accept": "application/json"},
            timeout=60,
        )

        print(f"  Status: {response.status_code}")

        if response.status_code == 200:
            data = response.json()
            print(f"  OK: Connection successful.")
            print(f"  Records returned: {len(data)}")
            if data:
                print(f"  Sample fields: {list(data[0].keys())}")
            return True
        else:
            print(f"  FAIL: Unexpected status code {response.status_code}")
            print(f"  Response: {response.text[:300]}")
            return False

    except requests.exceptions.ConnectionError:
        print(f"  FAIL: Cannot connect to {BASE_URL}")
        return False
    except requests.exceptions.Timeout:
        print(f"  FAIL: Connection timed out.")
        return False
    except Exception as e:
        print(f"  FAIL: {e}")
        return False


def main():
    print("=" * 50)
    print("MCP TDCC Server — Connection Test")
    print("=" * 50)

    print("\nNote: TDCC OpenData is a public API — no credentials required.")

    conn_ok = check_connection()
    if not conn_ok:
        print("\nConnection test failed.")
        sys.exit(1)

    print("\nAll checks passed. Ready to use.")


if __name__ == "__main__":
    main()
