# MCP TDCC

[![PyPI version](https://img.shields.io/pypi/v/mcp-tdcc)](https://pypi.org/project/mcp-tdcc/)
[![Python](https://img.shields.io/pypi/pyversions/mcp-tdcc)](https://pypi.org/project/mcp-tdcc/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)
[![GitHub stars](https://img.shields.io/github/stars/asgard-ai-platform/mcp-tdcc)](https://github.com/asgard-ai-platform/mcp-tdcc/stargazers)

[TDCC 臺灣集中保管結算所](https://www.tdcc.com.tw/)開放資料 MCP Server — 8 個 AI 可呼叫工具，透過 [Model Context Protocol](https://modelcontextprotocol.io/) 查詢台灣證券集保資料。

[English](README.md)

## 概述

透過 AI 查詢台灣中央證券存託的開放資料。可存取股權分散表、個股集保異動、境外基金淨值、電子投票資訊及 100+ 個資料集 — 全部透過自然語言對話操作。

**不需要 API 金鑰** — TDCC 開放資料是免費公開 API。

## 功能特色

- **8 個專用工具** — 證券基本資料、股權分散表、月/週集保異動、董監持股、境外基金淨值、電子投票，加上通用查詢涵蓋全部 100+ 端點
- **客戶端篩選** — 依證券代號、名稱、市場類型搜尋
- **BOM 處理** — 自動移除 API 回應中的 BOM 字元
- **自動重試** — 暫時性錯誤自動退避重試
- **零設定** — 不需要 API 金鑰，安裝即可使用

## 快速開始

### 安裝

```bash
pip install mcp-tdcc
```

從原始碼安裝：

```bash
git clone https://github.com/asgard-ai-platform/mcp-tdcc.git
cd mcp-tdcc
uv venv && source .venv/bin/activate
uv pip install -e .
```

不需要環境變數。TDCC 開放資料是公開 API。

### 搭配 Claude Code 使用

專案目錄中的 `.mcp.json` 會自動被偵測。

或在安裝後，以 Claude CLI 註冊 server：

```bash
claude mcp add --transport stdio tdcc -- mcp-tdcc
```

### 搭配 Claude Desktop 使用

加入 `~/Library/Application Support/Claude/claude_desktop_config.json`：

```json
{
  "mcpServers": {
    "tdcc": {
      "command": "mcp-tdcc"
    }
  }
}
```

### Cursor

加入 `.cursor/mcp.json`：

```json
{
  "mcpServers": {
    "tdcc": {
      "command": "mcp-tdcc"
    }
  }
}
```

## 使用範例

### 「我想知道 2330 台積電最近的狀態」

> **你：** 幫我查一下 2330 台積電最近的集保狀態

**AI 呼叫：**

```
get_securities_info(stock_code="2330")
get_shareholding_distribution(stock_code="2330")
get_stock_monthly_changes(stock_code="2330")
get_stock_weekly_balance(stock_code="2330")
```

**結果：** 回傳台積電基本資料、17 級距股權分散表（散戶 vs 法人）、月度集保異動分析、週餘額趨勢。

### 「台積電的股權分散表」

> **你：** 台積電的股權分散表，散戶跟大戶各佔多少？

**AI 呼叫：**

```
get_shareholding_distribution(stock_code="2330")
```

**結果：** `SUCCESS` — 17 個級距，從 1-999 股到 800,001 股以上，含各級距股東人數與持股比例。

### 「查 ETF 保管資料」

> **你：** 最近 ETF 保管狀況怎樣？0050 的集保戶數有多少？

**AI 呼叫：**

```
get_tdcc_opendata(endpoint_id="2-41", filter_field="證券代號", filter_value="0050")
```

**結果：** `SUCCESS` — ETF 月分析表，含月底保管單位數、增減數額、發行單位數、集保戶數。

### 「現在 TAIBIR 利率是多少？」

> **你：** 現在 TAIBIR 利率是多少？

**AI 呼叫：**

```
get_tdcc_opendata(endpoint_id="2-19", limit=5)
```

**結果：** `SUCCESS` — TAIBIR 歷史定盤利率，涵蓋 10 天期至 365 天期。

## 工具（8）

| 工具 | 說明 | 主要參數 |
|------|------|----------|
| `get_securities_info` | 證券基本資料查詢 | `stock_code`, `stock_name`, `market` |
| `get_shareholding_distribution` | 股權分散表查詢 | `stock_code` |
| `get_stock_monthly_changes` | 個別股票異動月分析 | `stock_code`, `market` |
| `get_stock_weekly_balance` | 保管有價證券週餘額 | `stock_code`, `market` |
| `get_director_shareholding` | 董監分戶保管查詢 | `stock_code` |
| `get_offshore_fund_nav` | 境外基金淨值查詢 | `fund_code`, `fund_name` |
| `get_evoting_info` | 股東電子投票查詢 | `stock_code`, `meeting_type` |
| `get_tdcc_opendata` | 通用開放資料查詢 | `endpoint_id`, `filter_field`, `filter_value`, `limit` |

## 資料來源

所有資料來自 [TDCC 開放資料 API](https://openapi-t.tdcc.com.tw/swagger-ui/index.html)：

- **100+ 個端點** 涵蓋證券、債券、基金、結構型商品、期信、電子投票
- **每日更新** 由臺灣集中保管結算所維護
- **免費公開** — 不需要註冊或 API 金鑰

## 架構

```
stdio (JSON-RPC 2.0)
  → mcp_server.py (入口)
    → app.py (FastMCP 單例)
      → tools/tdcc_tools.py (@mcp.tool() — 8 個工具 + 客戶端篩選)
        → connectors/rest_client.py (GET 請求 + BOM 移除 + 重試)
          → auth/none.py (無認證)
            → config/settings.py (100+ 端點路徑)
```

## 測試

```bash
python scripts/auth/test_connection.py   # 驗證 API 連線
python tests/test_all_tools.py           # 執行 12 個 E2E 測試
```

## 貢獻

詳見 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 授權

MIT License — 詳見 [LICENSE](LICENSE)。

## Asgard 生態系

使用 [Asgard MCP Template](https://github.com/asgard-ai-platform/mcp-template) 建置。查看完整 [Asgard AI Platform](https://github.com/asgard-ai-platform) 生態系（63+ MCP 伺服器）。
