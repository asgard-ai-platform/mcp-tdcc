#!/usr/bin/env python3
"""E2E test runner for all TDCC MCP tools.

Runs each tool against the live TDCC OpenData API.
No credentials required (public API).

Usage:
    python tests/test_all_tools.py
"""

import sys
import os
import asyncio
import traceback

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import tool modules to trigger @mcp.tool() registration
import tools.tdcc_tools  # noqa: F401

from app import mcp


results = []


def run_test(name: str, fn, **kwargs):
    """Run a single tool test and record the result."""
    print(f"\n{'='*60}")
    print(f"TEST: {name}")
    print(f"{'='*60}")
    try:
        result = fn(**kwargs)
        print(f"  PASS")
        if isinstance(result, dict):
            for key, value in result.items():
                if key == "data" and isinstance(value, list):
                    print(f"    {key}: [{len(value)} records]")
                    if value:
                        print(f"    sample: {value[0]}")
                else:
                    preview = str(value)
                    if len(preview) > 120:
                        preview = preview[:120] + "..."
                    print(f"    {key}: {preview}")
        results.append(("PASS", name))
    except Exception as e:
        print(f"  FAIL: {e}")
        traceback.print_exc()
        results.append(("FAIL", name))


def main():
    # Verify tool count
    tools_list = asyncio.run(mcp.list_tools())
    print(f"Registered tools: {len(tools_list)}")
    for tool in tools_list:
        print(f"  - {tool.name}: {tool.description[:80] if tool.description else 'no description'}")

    print(f"\n{'#'*60}")
    print(f"RUNNING E2E TESTS")
    print(f"{'#'*60}")

    # =========================================================================
    # Scenario: "I want to know the status of 2330 (TSMC) in the past year"
    # =========================================================================

    # Test 1: Look up 2330 basic info
    run_test(
        "get_securities_info — look up 2330 (TSMC)",
        tools.tdcc_tools.get_securities_info,
        stock_code="2330",
    )

    # Test 2: 2330 shareholding distribution (who holds how many shares)
    run_test(
        "get_shareholding_distribution — 2330 shareholding tiers",
        tools.tdcc_tools.get_shareholding_distribution,
        stock_code="2330",
    )

    # Test 3: 2330 monthly custody changes (listed market)
    run_test(
        "get_stock_monthly_changes — 2330 monthly analysis (listed)",
        tools.tdcc_tools.get_stock_monthly_changes,
        stock_code="2330",
    )

    # Test 4: 2330 weekly balance
    run_test(
        "get_stock_weekly_balance — 2330 weekly balance (listed)",
        tools.tdcc_tools.get_stock_weekly_balance,
        stock_code="2330",
    )

    # Test 5: 2330 director/supervisor shareholding
    run_test(
        "get_director_shareholding — 2330 director custody",
        tools.tdcc_tools.get_director_shareholding,
        stock_code="2330",
    )

    # =========================================================================
    # Other tool tests
    # =========================================================================

    # Test 6: Search securities by name
    run_test(
        "get_securities_info — search by name '台積電'",
        tools.tdcc_tools.get_securities_info,
        stock_name="台積電",
    )

    # Test 7: Offshore fund NAV
    run_test(
        "get_offshore_fund_nav — first 50 funds",
        tools.tdcc_tools.get_offshore_fund_nav,
    )

    # Test 8: E-voting info for 2330
    run_test(
        "get_evoting_info — 2330 annual meeting e-voting",
        tools.tdcc_tools.get_evoting_info,
        stock_code="2330",
        meeting_type="annual",
    )

    # Test 9: E-voting statistics
    run_test(
        "get_evoting_info — e-voting participation statistics",
        tools.tdcc_tools.get_evoting_info,
        meeting_type="statistics",
    )

    # Test 10: Generic query — ETF monthly analysis
    run_test(
        "get_tdcc_opendata — ETF monthly analysis (2-41)",
        tools.tdcc_tools.get_tdcc_opendata,
        endpoint_id="2-41",
        limit=5,
    )

    # Test 11: Generic query — TAIBIR historical rates
    run_test(
        "get_tdcc_opendata — TAIBIR 01 historical rates (2-19)",
        tools.tdcc_tools.get_tdcc_opendata,
        endpoint_id="2-19",
        limit=5,
    )

    # Test 12: Generic query — Futures fund NAV (5-4)
    run_test(
        "get_tdcc_opendata — Futures trust fund NAV (5-4)",
        tools.tdcc_tools.get_tdcc_opendata,
        endpoint_id="5-4",
        limit=5,
    )

    # =========================================================================
    # Summary
    # =========================================================================
    print(f"\n{'#'*60}")
    print(f"TEST SUMMARY")
    print(f"{'#'*60}")

    passed = sum(1 for status, _ in results if status == "PASS")
    failed = sum(1 for status, _ in results if status == "FAIL")

    for status, name in results:
        icon = "+" if status == "PASS" else "X"
        print(f"  [{icon}] {name}")

    print(f"\nTotal: {len(results)} | Passed: {passed} | Failed: {failed}")

    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
