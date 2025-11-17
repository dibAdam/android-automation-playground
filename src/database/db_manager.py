from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any, Dict, Iterable

from ..utils.helpers import RunResult, ensure_directory


class DBManager:
    """Tiny SQLite helper to keep track of automation runs."""

    def __init__(self, db_path: str | Path = "./logs/runs.db") -> None:
        self.db_path = Path(db_path)
        ensure_directory(self.db_path.parent)

    def initialize(self) -> None:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS runs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    automation TEXT NOT NULL,
                    success INTEGER NOT NULL,
                    message TEXT,
                    metadata TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            conn.commit()

    def log_run(self, result: RunResult) -> None:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """
                INSERT INTO runs (automation, success, message, metadata)
                VALUES (?, ?, ?, ?)
                """,
                (
                    result.automation,
                    int(result.success),
                    result.message,
                    result.to_json(),
                ),
            )
            conn.commit()

    def fetch_recent(self, limit: int = 10) -> Iterable[Dict[str, Any]]:
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute(
                "SELECT automation, success, message, metadata, created_at FROM runs "
                "ORDER BY created_at DESC LIMIT ?",
                (limit,),
            ).fetchall()
            return [dict(row) for row in rows]
