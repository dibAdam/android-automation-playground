from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional


class DummyDevice:
    """Very small stub so examples can run without real hardware."""

    def __init__(self, logger) -> None:  # noqa: ANN001 - simple stub
        self.logger = logger
        self.serial = "dummy-emulator"
        self.info = {"manufacturer": "ExampleCorp", "model": "VirtualDevice"}
        self._started_apps: list[Dict[str, Any]] = []

    def app_start(self, package: str, activity: Optional[str] = None) -> None:
        self._started_apps.append({"package": package, "activity": activity})
        self.logger.info("Starting app %s (activity=%s)", package, activity)

    def click(self, description: str) -> None:
        self.logger.info("Clicking on '%s'", description)

    def set_text(self, selector: str, text: str) -> None:
        self.logger.info("Setting text '%s' on '%s'", text, selector)

    def screenshot(self, path: str) -> None:
        self.logger.info("Saving screenshot to %s", path)
        Path(path).write_bytes(b"dummy screenshot content")


@dataclass
class DeviceManager:
    config: Dict[str, Any]
    logger: Any
    _device: Optional[Any] = None

    def connect(self) -> Any:  # noqa: ANN401 - third-party device instance
        if self._device:
            return self._device
        try:
            import uiautomator2 as u2

            timeout = self.config.get("connection_timeout", 15)
            self.logger.info("Attempting to connect to Android device (timeout=%ss)", timeout)
            self._device = u2.connect(timeout=timeout)
            self.logger.info("Connected to device %s", getattr(self._device, "serial", "?"))
        except Exception as exc:  # noqa: BLE001
            self.logger.warning("uiautomator2 connection failed (%s). Falling back to DummyDevice.", exc)
            self._device = DummyDevice(self.logger)
        return self._device

    def get_device(self) -> Any:  # noqa: ANN401
        return self.connect()
