# Contributing

Thank you for contributing to MCP TDCC!

## Setup

```bash
git clone https://github.com/asgard-ai-platform/mcp-tdcc.git
cd mcp-tdcc
uv venv && source .venv/bin/activate
uv pip install -e .
```

No credentials needed — TDCC OpenData is a public API.

## Adding a New Tool

1. **Add the tool** in `tools/tdcc_tools.py`:
   ```python
   from app import mcp
   from pydantic import Field
   from connectors.rest_client import api_get

   @mcp.tool()
   def get_bond_info(
       bond_code: Optional[str] = Field(default=None, description="Bond code to look up."),
   ) -> dict:
       """Query TDCC bond basic information (債券基本資料)."""
       bond_code = _val(bond_code, "")
       data = api_get("1-8-1")
       results = _filter_by_code(data, bond_code, ["債券代號"]) if bond_code else data[:50]
       return {"total": len(results), "data": results}
   ```
2. **Add endpoint** (if new) in `config/settings.py` ENDPOINTS dict
3. **Add test** in `tests/test_all_tools.py`
4. **Verify**: Run `python tests/test_all_tools.py`

## Code Conventions

- English for code, docstrings, and tool descriptions
- Use `api_get()` from `connectors/rest_client.py` — never call `requests` directly in tool functions
- All tools return `dict` with `total` and `data` keys
- Use `_val()` helper for optional parameters
- Use Pydantic `Field()` for parameter descriptions

## Testing

All tests run against the live TDCC API (public, no credentials):
```bash
python scripts/auth/test_connection.py   # Validate connectivity
python tests/test_all_tools.py           # Run all tool tests
```

## Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feat/add-new-tool`
3. Make your changes
4. Run tests
5. Submit a PR with a clear description
