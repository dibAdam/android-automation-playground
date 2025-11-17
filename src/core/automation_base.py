from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any, Dict, Optional

from ..database.db_manager import DBManager
from ..utils.helpers import RunResult, ensure_directory, load_yaml
from ..utils.logger import get_logger
from .device_manager import DeviceManager


class AutomationBase(ABC):
    """Shared functionality for all automations."""

    name: str = "base"

    def __init__(
        self,
        *,
        settings_path: str | Path = "config/settings.yaml",
        apps_path: str | Path = "config/apps.yaml",
    ) -> None:
        self.settings = load_yaml(settings_path)
        self.apps = load_yaml(apps_path)
        self.logger = get_logger(self.__class__.__name__, self.settings.get("logging"))
        self.device_manager = DeviceManager(self.settings.get("device", {}), self.logger)
        self.db = DBManager()
        self.db.initialize()
        self.download_dir = ensure_directory(self.settings.get("downloads", {}).get("path", "./downloads"))

    @property
    def app_config(self) -> Dict[str, Any]:
        return self.apps.get(self.name, {})

    def setup(self) -> None:
        self.logger.debug("Setup complete for %s", self.name)

    @abstractmethod
    def run(self) -> RunResult:
        """Concrete automations implement their own workflow."""

    def teardown(self) -> None:
        self.logger.debug("Teardown complete for %s", self.name)

    def execute(self) -> RunResult:
        self.setup()
        result: Optional[RunResult] = None
        try:
            result = self.run()
            return result
        finally:
            if result:
                self.db.log_run(result)
                self.logger.info(
                    "Automation '%s' finished with success=%s",
                    result.automation,
                    result.success,
                )
            self.teardown()
