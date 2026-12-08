# Best AI Shorts Formula: hook, caption and retention locks in 276 characters.
from pathlib import Path

FORMULA = "Hook 0-2s: 06:00 alarm, moved balance, 'My AI farmed while I slept\u2014one move failed.' Captions word-by-word bold center; highlight times, sums, FAIL. Beats 02:00/03:30/05:00, re-hook 18s, fail 23s, balance + tomorrow's question loops. Veo+ElevenLabs+CapCut; same 3 locks daily."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(f"{FORMULA}\n", encoding="utf-8")
