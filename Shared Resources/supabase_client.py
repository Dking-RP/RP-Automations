"""
Regent Protocol -- Supabase Client

Provides a shared Supabase client using httpx + PostgREST API directly.
This avoids the supabase-py dependency chain issues with Python 3.14.

Usage:
    from importlib import import_module
    sb = import_module("Shared Resources.supabase_client")
    client = sb.get_client()

    # Insert
    client.insert("leads", {"name": "Acme Corp", "status": "new"})

    # Select
    rows = client.select("leads", filters={"status": "eq.new"})

    # Update
    client.update("leads", {"status": "contacted"}, match={"id": "eq.123"})

    # Delete
    client.delete("leads", match={"id": "eq.123"})
"""

import sys
from pathlib import Path
import importlib
import httpx

# Allow imports from the project root
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
config = importlib.import_module("Shared Resources.config")


class SupabaseClient:
    """Lightweight Supabase REST client using httpx."""

    def __init__(self, url: str, key: str):
        self.base_url = f"{url}/rest/v1"
        self.headers = {
            "apikey": key,
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "Prefer": "return=representation",
        }

    def select(self, table: str, columns: str = "*", filters: dict | None = None, limit: int | None = None) -> list:
        """Select rows from a table.

        Args:
            table: Table name
            columns: Comma-separated column names (default: all)
            filters: Dict of column=filter pairs, e.g. {"status": "eq.new"}
            limit: Max rows to return
        """
        params = {"select": columns}
        if filters:
            params.update(filters)
        if limit:
            headers = {**self.headers, "Range": f"0-{limit - 1}"}
        else:
            headers = self.headers

        resp = httpx.get(f"{self.base_url}/{table}", headers=headers, params=params)
        resp.raise_for_status()
        return resp.json()

    def insert(self, table: str, data: dict | list) -> list:
        """Insert one or more rows into a table."""
        resp = httpx.post(f"{self.base_url}/{table}", headers=self.headers, json=data)
        resp.raise_for_status()
        return resp.json()

    def update(self, table: str, data: dict, match: dict) -> list:
        """Update rows matching the filter.

        Args:
            table: Table name
            data: Fields to update
            match: Dict of column=filter pairs to match rows
        """
        resp = httpx.patch(
            f"{self.base_url}/{table}", headers=self.headers, json=data, params=match
        )
        resp.raise_for_status()
        return resp.json()

    def delete(self, table: str, match: dict) -> list:
        """Delete rows matching the filter."""
        resp = httpx.delete(
            f"{self.base_url}/{table}", headers=self.headers, params=match
        )
        resp.raise_for_status()
        return resp.json()

    def rpc(self, function_name: str, params: dict | None = None) -> any:
        """Call a Supabase RPC function."""
        resp = httpx.post(
            f"{self.base_url}/rpc/{function_name}",
            headers=self.headers,
            json=params or {},
        )
        resp.raise_for_status()
        return resp.json()


_client: SupabaseClient | None = None


def get_client() -> SupabaseClient:
    """Get or create the Supabase client (singleton)."""
    global _client
    if _client is None:
        if not config.SUPABASE_URL or not config.SUPABASE_SERVICE_ROLE_KEY:
            raise RuntimeError(
                "SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY must be set in .env"
            )
        _client = SupabaseClient(config.SUPABASE_URL, config.SUPABASE_SERVICE_ROLE_KEY)
    return _client


if __name__ == "__main__":
    try:
        client = get_client()
        # Test: query a non-existent table to verify auth works
        try:
            client.select("_test_connection", limit=1)
            print("Supabase connection: OK")
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                # 404 means auth worked but table doesn't exist -- that's fine
                print("Supabase connection: OK (authenticated, no tables yet)")
            elif e.response.status_code in (401, 403):
                print(f"Supabase connection: FAILED (auth error: {e.response.status_code})")
            else:
                print(f"Supabase connection: OK (status {e.response.status_code})")
    except Exception as e:
        print(f"Supabase connection: FAILED ({e})")
