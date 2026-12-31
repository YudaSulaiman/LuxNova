import unittest
from unittest.mock import Mock, call, patch

from PIL import Image

from luxnova.daily import reach_home
from luxnova.login import ASSETS, identify


class LoginTest(unittest.TestCase):
    def test_reference_screens(self):
        states = {
            "login_bonus_calendar": "calendar",
            "login_bonus_rewards": "rewards",
            "login_announcements_banner": "announcement",
            "login_announcements_browser_confirmation": "browser_prompt",
        }
        for path in ASSETS.glob("*/*"):
            if path.suffix not in (".jpg", ".png"):
                continue
            expected = states.get(path.stem, "unknown")
            if path.stem.startswith("base_home_map_"):
                expected = "home"
            with self.subTest(path=path.name), Image.open(path) as frame:
                self.assertEqual(identify(frame), expected)

    @patch("luxnova.daily.time.sleep")
    def test_login_sequence(self, sleep):
        def frames():
            for name in [
                "login/login_bonus_calendar.jpg",
                "login/login_bonus_rewards.png",
                "login/login_announcements_banner.jpg",
                "tavern/tavern_before_opening_confirmation.png",
                "login/login_announcements_browser_confirmation.jpg",
                "base/base_home_map_zoomed_in_01.jpg",
            ]:
                with Image.open(ASSETS / name) as frame:
                    yield frame
                    yield frame

        click = Mock()
        reach_home(frames().__next__, click)
        self.assertEqual(click.call_args_list, [
            call(360, 380), call(360, 290), call(360, 375), call(302, 270),
        ])

    @patch("luxnova.daily.time.sleep")
    def test_already_home(self, sleep):
        click = Mock()
        with Image.open(ASSETS / "base/base_home_map_zoomed_out_02.jpg") as frame:
            reach_home(lambda: frame, click)
        click.assert_not_called()
