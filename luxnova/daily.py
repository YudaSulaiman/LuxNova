"""Advance through login and stop on the home map."""

import time

from .login import TARGETS, identify


def reach_home(capture, click, timeout=60):
    deadline = time.monotonic() + timeout
    previous = None
    while time.monotonic() < deadline:
        state = identify(capture())
        if state == previous:
            if state == "home":
                print("Home map reached.")
                return
            if state in TARGETS:
                print(f"Advancing {state}...", flush=True)
                click(*TARGETS[state][2])
                previous = None
                time.sleep(1)
                continue
        previous = state
        time.sleep(0.35)
    raise TimeoutError("Home map not detected within the time limit.")


def run():
    import sys

    if sys.platform != "win32":
        raise RuntimeError("Live login requires GamesPlayAssist.exe on Windows.")

    from .window import GameWindow

    print("Focus GamesPlayAssist within 5 seconds. Ctrl+C to stop.", flush=True)
    time.sleep(5)
    game = GameWindow()
    reach_home(game.capture, game.click)
