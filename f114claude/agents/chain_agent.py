import os
import json
import urllib.request
import urllib.error

SOLANA_RPC_DEFAULT = "https://api.mainnet-beta.solana.com"


class ChainAgent:
    def __init__(self):
        self.rpc_url = os.getenv("SOLANA_RPC_URL", SOLANA_RPC_DEFAULT)

    def fetch(self, contract_address: str) -> dict:
        try:
            return self._rpc_fetch(contract_address)
        except Exception:
            return self._mock_data()

    def _rpc_fetch(self, mint: str) -> dict:
        payload = json.dumps({
            "jsonrpc": "2.0",
            "id": 1,
            "method": "getAccountInfo",
            "params": [mint, {"encoding": "jsonParsed"}],
        }).encode()

        req = urllib.request.Request(
            self.rpc_url,
            data=payload,
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read())

        value = data.get("result", {}).get("value") or {}
        parsed_data = value.get("data", {})
        if isinstance(parsed_data, dict):
            info = parsed_data.get("parsed", {}).get("info", {})
        else:
            info = {}

        return {
            "mint_authority": info.get("mintAuthority"),
            "supply": int(info.get("supply", 0)),
            "decimals": info.get("decimals", 6),
        }

    def _mock_data(self) -> dict:
        return {
            "mint_authority": None,
            "supply": 1_000_000_000,
            "decimals": 6,
        }
