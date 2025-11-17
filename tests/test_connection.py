import unittest

from src.automations.anime_downloader import AnimeDownloaderAutomation


class AnimeDownloaderAutomationTest(unittest.TestCase):
    def test_execute_returns_successful_result(self) -> None:
        automation = AnimeDownloaderAutomation()
        result = automation.execute()
        self.assertTrue(result.success)
        self.assertTrue(result.metadata.get("screenshot"))


if __name__ == "__main__":
    unittest.main()