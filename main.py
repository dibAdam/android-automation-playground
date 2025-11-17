from __future__ import annotations

import argparse
from typing import Dict, Type

from src.automations.anime_downloader import AnimeDownloaderAutomation
from src.automations.custom_automation import CustomAutomation
from src.utils.helpers import RunResult

AUTOMATIONS: Dict[str, Type[AnimeDownloaderAutomation]] = {
    "anime": AnimeDownloaderAutomation,
    "custom": CustomAutomation,
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Auto Android demo runner.")
    parser.add_argument(
        "--automation",
        choices=AUTOMATIONS.keys(),
        default="anime",
        help="Automation to execute",
    )
    return parser.parse_args()


def main() -> RunResult:
    args = parse_args()
    automation_cls = AUTOMATIONS[args.automation]
    automation = automation_cls()
    result = automation.execute()
    return result


if __name__ == "__main__":
    run_result = main()
    print(f"Automation: {run_result.automation}")
    print(f"Success   : {run_result.success}")
    print(f"Message   : {run_result.message}")
    if run_result.metadata:
        print(f"Metadata  : {run_result.metadata}")
