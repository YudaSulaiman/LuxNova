"""Recognize the login overlays and the unobstructed base map."""

from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageChops, ImageStat


ASSETS = Path(__file__).resolve().parents[1] / "assets" / "daily_automation"
SIZE = (720, 405)

# Use stable text and controls instead of seasonal artwork or reward contents.
# Rectangles and click centers use the normalized game viewport.
TARGETS = {
    "calendar": ("login/login_bonus_calendar.jpg", (316, 370, 404, 389), (360, 380)),
    "rewards": ("login/login_bonus_rewards.png", (316, 281, 405, 299), (360, 290)),
    "announcement": ("login/login_announcements_banner.jpg", (344, 369, 376, 382), (360, 375)),
    "browser_prompt": ("login/login_announcements_browser_confirmation.jpg",
                       (282, 262, 322, 276), (302, 270)),
}


@lru_cache(maxsize=None)
def reference(path):
    with Image.open(ASSETS / path) as image:
        return image.convert("RGB").resize(SIZE)


def identify(image):
    width, height = image.size
    if abs(width / height - 16 / 9) > 0.01:
        raise ValueError("Expected a 16:9 game viewport without borders.")
    frame = image.convert("RGB").resize(SIZE)

    def matches(path, box, tolerance):
        diff = ImageChops.difference(frame.crop(box), reference(path).crop(box))
        return max(ImageStat.Stat(diff).mean) < tolerance

    for name, (path, box, _) in TARGETS.items():
        if name == "browser_prompt" and not matches(path, (208, 178, 510, 193), 22):
            continue
        if matches(path, box, 23):
            return name

    # Both controls must be visible at normal brightness, even when zoomed in.
    home = "base/base_home_map_zoomed_out_01.jpg"
    if matches(home, (43, 358, 102, 384), 32) and matches(home, (657, 187, 703, 218), 32):
        return "home"
    return "unknown"
