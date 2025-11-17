from __future__ import annotations

from datetime import datetime
from pathlib import Path

from ..core.automation_base import AutomationBase
from ..utils.helpers import RunResult


class AnimeDownloaderAutomation(AutomationBase):
    name = "anime_app"

    def run(self) -> RunResult:
        config = self.app_config
        device = self.device_manager.get_device()

        package = config.get("package_name", "com.example.animeapp")
        main_activity = config.get("activities", {}).get("main")
        search_activity = config.get("activities", {}).get("search")

        device.app_start(package, main_activity)
        self.logger.info("Launched %s", package)

        elements = config.get("elements", {})
        device.click(elements.get("search_button", "Search"))
        query = "My Favorite Anime"
        device.set_text(elements.get("search_input", "searchInput"), query)
        self.logger.info("Searching for '%s'", query)
        device.click(elements.get("download_button", "Download"))

        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        screenshot_path = Path(self.download_dir) / f"{self.name}_{timestamp}.png"
        device.screenshot(str(screenshot_path))

        metadata = {
            "package": package,
            "screenshot": str(screenshot_path),
        }
        return RunResult(
            automation=self.__class__.__name__,
            success=True,
            message="Anime download simulated successfully.",
            metadata=metadata,
        )
