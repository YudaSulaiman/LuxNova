# LuxNova

A collection of tools for Dot Abyss.

## Daily login on Windows

From the repository root, use Python 3.10+ in PowerShell.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m luxnova daily
```

Open the game first. After running the command, switch to GamesPlayAssist.exe
within five seconds. Keep the entire game visible in a 16:9 client area without
black bars. Leave the mouse idle while LuxNova runs.

LuxNova clicks through the login calendar and reward message, selects 閉じる
on announcements and the browser prompt, then exits on either home map zoom
level. It checks each screen twice before acting. Unrecognized screens receive
no clicks. The run stops after 60 seconds or if the game loses focus, moves,
or changes size. Press Ctrl+C in the terminal to cancel.

The reference screenshots under `assets/daily_automation` are required.
Run `python -m unittest discover -s tests` to test recognition and the login
sequence offline without sending mouse input.
