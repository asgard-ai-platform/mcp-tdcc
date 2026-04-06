"""TDCC OpenData MCP tools.

Provides AI-callable tools for querying Taiwan Depository & Clearing Corporation
open data: securities info, shareholding distribution, stock custody changes,
offshore funds, e-voting, and more.
"""

from typing import Optional

from pydantic import Field
from pydantic.fields import FieldInfo

from app import mcp
from connectors.rest_client import api_get


def _val(v, default=""):
    """Resolve a parameter value, handling FieldInfo defaults from direct calls."""
    if v is None or isinstance(v, FieldInfo):
        return default
    return v


def _filter_by_code(data: list, code: str, code_fields: list[str]) -> list:
    """Filter records where any of code_fields contains the given code."""
    if not code:
        return data
    return [
        row for row in data
        if any(code in str(row.get(f, "")) for f in code_fields)
    ]


def _filter_by_name(data: list, name: str, name_fields: list[str]) -> list:
    """Filter records where any of name_fields contains the given name substring."""
    if not name:
        return data
    return [
        row for row in data
        if any(name in str(row.get(f, "")) for f in name_fields)
    ]


# =============================================================================
# Tool 1: Securities Basic Info (1-1)
# =============================================================================

@mcp.tool()
def get_securities_info(
    stock_code: Optional[str] = Field(default=None, description="Securities code to look up, e.g. '2330'. Partial match supported."),
    stock_name: Optional[str] = Field(default=None, description="Securities name keyword to search, e.g. '台積電'. Partial match supported."),
    market: Optional[str] = Field(default=None, description="Market filter: '上市', '上櫃', or '興櫃'."),
) -> dict:
    """Query TDCC securities basic information (證券基本資料).

    Returns securities code, name, market type, share transfer agent, status, and par value.
    Use stock_code or stock_name to filter; returns all if no filter given (limited to 50).
    """
    stock_code = _val(stock_code, "")
    stock_name = _val(stock_name, "")
    market = _val(market, "")

    data = api_get("1-1")
    results = data

    if stock_code:
        results = _filter_by_code(results, stock_code, ["證券代號"])
    if stock_name:
        results = _filter_by_name(results, stock_name, ["證券名稱"])
    if market:
        results = [r for r in results if market in str(r.get("市場別", ""))]

    if not stock_code and not stock_name:
        results = results[:50]

    return {
        "total": len(results),
        "data": results,
    }


# =============================================================================
# Tool 2: Shareholding Distribution (1-5)
# =============================================================================

@mcp.tool()
def get_shareholding_distribution(
    stock_code: str = Field(description="Securities code, e.g. '2330'."),
) -> dict:
    """Query TDCC shareholding distribution by tier (集保戶股權分散表).

    Shows the number of shareholders and shares held at each tier level for a given stock.
    Essential for analyzing retail vs institutional ownership structure.
    """
    data = api_get("1-5")
    results = _filter_by_code(data, stock_code, ["證券代號"])

    return {
        "stock_code": stock_code,
        "total_tiers": len(results),
        "data": results,
    }


# =============================================================================
# Tool 3: Stock Monthly Changes (2-22, 2-23, 2-24)
# =============================================================================

@mcp.tool()
def get_stock_monthly_changes(
    stock_code: str = Field(description="Stock code, e.g. '2330'."),
    market: Optional[str] = Field(default=None, description="Market type: 'listed' (上市, default), 'otc' (上櫃), or 'emerging' (興櫃)."),
) -> dict:
    """Query TDCC monthly custody change analysis for a stock (個別股票異動月分析表).

    Shows month-end custody shares, changes from previous month, percentage change,
    issued shares, and number of shareholders. Useful for tracking custody trends.
    """
    market = _val(market, "listed")

    endpoint_map = {
        "listed": "2-22",
        "otc": "2-23",
        "emerging": "2-24",
    }
    endpoint = endpoint_map.get(market, "2-22")

    data = api_get(endpoint)
    results = _filter_by_code(data, stock_code, ["股票代號"])

    return {
        "stock_code": stock_code,
        "market": market,
        "total_months": len(results),
        "data": results,
    }


# =============================================================================
# Tool 4: Stock Weekly Balance (2-25, 2-26)
# =============================================================================

@mcp.tool()
def get_stock_weekly_balance(
    stock_code: str = Field(description="Stock code, e.g. '2330'."),
    market: Optional[str] = Field(default=None, description="Market type: 'listed' (上市, default) or 'otc' (上櫃)."),
) -> dict:
    """Query TDCC weekly custody balance for a stock (保管有價證券週餘額表).

    Shows weekly balance, change from previous week, and issuance ratio.
    Useful for short-term custody movement tracking.
    """
    market = _val(market, "listed")

    endpoint_map = {
        "listed": "2-25",
        "otc": "2-26",
    }
    endpoint = endpoint_map.get(market, "2-25")

    data = api_get(endpoint)
    results = _filter_by_code(data, stock_code, ["股票代號"])

    return {
        "stock_code": stock_code,
        "market": market,
        "total_weeks": len(results),
        "data": results,
    }


# =============================================================================
# Tool 5: Director/Supervisor Shareholding (1-4)
# =============================================================================

@mcp.tool()
def get_director_shareholding(
    stock_code: str = Field(description="Securities code, e.g. '2330'."),
) -> dict:
    """Query TDCC director and supervisor segregated custody data (發行人董監分戶保管).

    Shows custody shares under director/supervisor segregated accounts,
    mandatory custody total shares, and issued shares for a given stock.
    """
    data = api_get("1-4")
    results = _filter_by_code(data, stock_code, ["證券代號"])

    return {
        "stock_code": stock_code,
        "total": len(results),
        "data": results,
    }


# =============================================================================
# Tool 6: Offshore Fund NAV (3-4)
# =============================================================================

@mcp.tool()
def get_offshore_fund_nav(
    fund_code: Optional[str] = Field(default=None, description="Fund code to look up. Partial match supported."),
    fund_name: Optional[str] = Field(default=None, description="Fund name keyword to search. Partial match supported."),
) -> dict:
    """Query TDCC offshore fund net asset values (境外基金淨值).

    Returns latest NAV for offshore funds registered in Taiwan.
    Use fund_code or fund_name to filter; returns first 50 if no filter given.
    """
    fund_code = _val(fund_code, "")
    fund_name = _val(fund_name, "")

    data = api_get("3-4")
    results = data

    if fund_code:
        results = _filter_by_code(results, fund_code, ["基金代碼"])
    if fund_name:
        results = _filter_by_name(results, fund_name, ["基金名稱"])

    if not fund_code and not fund_name:
        results = results[:50]

    return {
        "total": len(results),
        "data": results,
    }


# =============================================================================
# Tool 7: E-Voting Info (6-1, 6-2, 6-3)
# =============================================================================

@mcp.tool()
def get_evoting_info(
    stock_code: Optional[str] = Field(default=None, description="Securities code, e.g. '2330'. Partial match supported."),
    meeting_type: Optional[str] = Field(default=None, description="Meeting type: 'annual' (常會, default), 'special' (臨時會), or 'statistics' (投票比率統計)."),
) -> dict:
    """Query TDCC shareholder e-voting information (股東e票通).

    Shows upcoming shareholder meetings with e-voting, including meeting dates
    and voting periods. Use 'statistics' to get e-voting participation ratios.
    """
    stock_code = _val(stock_code, "")
    meeting_type = _val(meeting_type, "annual")

    endpoint_map = {
        "annual": "6-1",
        "special": "6-2",
        "statistics": "6-3",
    }
    endpoint = endpoint_map.get(meeting_type, "6-1")

    data = api_get(endpoint)
    results = data

    if stock_code:
        results = _filter_by_code(results, stock_code, ["證券代號"])

    if not stock_code:
        results = results[:50]

    return {
        "meeting_type": meeting_type,
        "total": len(results),
        "data": results,
    }


# =============================================================================
# Tool 8: Generic TDCC OpenData Query
# =============================================================================

@mcp.tool()
def get_tdcc_opendata(
    endpoint_id: str = Field(description="TDCC endpoint ID, e.g. '1-1', '2-22', '3-4', '5-4'. See TDCC API docs for full list."),
    filter_field: Optional[str] = Field(default=None, description="Field name to filter on (exact Chinese field name from the API response)."),
    filter_value: Optional[str] = Field(default=None, description="Value to match in the filter field (partial match)."),
    limit: Optional[int] = Field(default=None, description="Maximum number of records to return. Default 100."),
) -> dict:
    """Query any TDCC OpenData endpoint by ID (通用 TDCC 開放資料查詢).

    Covers all 100+ TDCC endpoints. Use endpoint_id like '1-1' for securities info,
    '2-41' for ETF analysis, '3-2' for offshore fund data, '5-4' for futures fund NAV, etc.

    Available endpoint categories:
    - 1-x: Share administration (證券基本資料, 股權分散表, 債券, 私募...)
    - 2-x: Statistics (月分析表, 週餘額表, TAIBIR利率, 票券統計...)
    - 3-x: Offshore funds (基金基本資料, 淨值, 配息, 市場統計...)
    - 4-x: Offshore structured products (商品總覽, 參考價格, 配息...)
    - 5-x: Futures trust funds (基金總覽, 淨值, 銷售統計...)
    - 6-x: Shareholder e-voting (電子投票資訊, 投票比率統計)
    """
    filter_field = _val(filter_field, "")
    filter_value = _val(filter_value, "")
    limit = _val(limit, 100)
    if isinstance(limit, str):
        limit = int(limit)

    data = api_get(endpoint_id)
    results = data

    if filter_field and filter_value:
        results = [
            row for row in results
            if filter_value in str(row.get(filter_field, ""))
        ]

    results = results[:limit]

    return {
        "endpoint_id": endpoint_id,
        "total": len(results),
        "data": results,
    }
