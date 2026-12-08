"""Database connection and query utilities for Zotero SQLite."""

import sqlite3
from collections.abc import Generator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import polars as pl


class ZoteroDatabase:
    """Read-only interface to Zotero SQLite database."""

    def __init__(self, database_path: Path | str):
        """Initialize database connection.

        Args:
            database_path: Path to zotero.sqlite file.

        Raises:
            FileNotFoundError: If database file doesn't exist.
        """
        self.database_path = Path(database_path)
        if not self.database_path.exists():
            raise FileNotFoundError(f"Zotero database not found: {self.database_path}")

    @contextmanager
    def connection(self) -> Generator[sqlite3.Connection, None, None]:
        """Context manager for read-only database connection."""
        # Use file URI with mode=ro for read-only access
        uri = f"file:{self.database_path}?mode=ro"
        conn = sqlite3.connect(uri, uri=True)
        try:
            yield conn
        finally:
            conn.close()

    def get_table_names(self) -> list[str]:
        """Get all table names in the database."""
        with self.connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            return [row[0] for row in cursor.fetchall()]

    def get_column_names(self, table_name: str) -> list[str]:
        """Get column names for a table.

        Raises:
            ValueError: If the database has no table of that name.
        """
        if table_name not in self.get_table_names():
            raise ValueError(f"Database has no table named {table_name!r}")
        with self.connection() as conn:
            cursor = conn.cursor()
            # The name is one of the database's own tables; quoted as an identifier.
            quoted = table_name.replace('"', '""')
            cursor.execute(f'SELECT * FROM "{quoted}" LIMIT 0')
            return [desc[0] for desc in cursor.description]

    def query(self, sql: str, params: list[Any] | tuple[Any, ...] | None = None) -> pl.DataFrame:
        """Execute a query and return results as DataFrame.

        Args:
            sql: SQL query string.
            params: Optional query parameters for ? placeholders.

        Returns:
            DataFrame with query results.
        """
        with self.connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, params or [])
            columns = [desc[0] for desc in cursor.description]
            rows = cursor.fetchall()
            return pl.DataFrame({col: [row[i] for row in rows] for i, col in enumerate(columns)})
