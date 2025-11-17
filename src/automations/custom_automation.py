from __future__ import annotations

from ..core.automation_base import AutomationBase
from ..utils.helpers import RunResult


class CustomAutomation(AutomationBase):
    name = "custom"

    def run(self) -> RunResult:
        self.logger.info("Running your custom automation logic here.")
        return RunResult(
            automation=self.__class__.__name__,
            success=True,
            message="Custom automation executed placeholder logic.",
        )
