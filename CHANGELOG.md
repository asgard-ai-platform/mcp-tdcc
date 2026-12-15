# Changelog

## [0.1.1] - 2026-12-15

### Fixed
- Cap the `mcp` dependency below 2.0. mcp 2.x removed `mcp.server.fastmcp`, so fresh installs that resolved mcp 2.x failed at startup.

## [0.1.0] - 2026-04-06

### Added
- 8 MCP tools for TDCC OpenData:
  - `get_securities_info` — Securities basic data query
  - `get_shareholding_distribution` — Shareholding distribution by tier
  - `get_stock_monthly_changes` — Monthly custody change analysis
  - `get_stock_weekly_balance` — Weekly custody balance
  - `get_director_shareholding` — Director/supervisor custody data
  - `get_offshore_fund_nav` — Offshore fund NAV query
  - `get_evoting_info` — Shareholder e-voting information
  - `get_tdcc_opendata` — Generic query for all 100+ endpoints
- REST connector with BOM stripping and retry
- No-auth module for public API
- 100+ TDCC endpoint mappings in config
- Connection test script
- 12 E2E tests (including 2330/TSMC scenario)
- GitHub Actions publish workflow for PyPI
- English and Traditional Chinese README
