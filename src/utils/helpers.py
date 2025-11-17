from __future__ import annotations

import json
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, Optional

import yaml


def load_yaml(path: str | Path) -> Dict[str, Any]:
    """Read a YAML file and return a dictionary (empty if file missing)."""
    file_path = Path(path)
    if not file_path.exists():
        return {}
    with file_path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}


def ensure_directory(path: str | Path) -> Path:
    """Create the directory if it does not exist and return the Path."""
    directory = Path(path)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def retry(operation: Callable[[], Any], *, retries: int = 3, delay: float = 1.0) -> Any:
    """Simple retry helper with a blocking sleep between attempts."""
    last_error: Optional[Exception] = None
    for attempt in range(1, retries + 1):
        try:
            return operation()
        except Exception as exc:  # noqa: BLE001
            last_error = exc
            if attempt == retries:
                break
            time.sleep(delay)
    if last_error:
        raise last_error
    raise RuntimeError("Retry helper exited unexpectedly.")


@dataclass
class RunResult:
    automation: str
    success: bool
    message: str = ""
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_json(self) -> str:
        return json.dumps(
            {
                "automation": self.automation,
                "success": self.success,
                "message": self.message,
                "metadata": self.metadata,
            }
        )
