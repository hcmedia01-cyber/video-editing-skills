"""Lay the chosen takes end to end (silence trimmed, pauses from script.json) and write
narration.wav + timeline.json (sentence and word times on the final clock).
Takes come from pick.json ({"s01": 2, ...}) when present, else the best Whisper match.
Run: <venv with numpy + soundfile>/bin/python voice_assemble.py <job>/voice"""
import json, sys
from pathlib import Path
import numpy as np, soundfile as sf

VOICE = Path(sys.argv[1])
LEAD = 2.0  # seconds of music/hook before the first word
script = json.loads((VOICE / "script.json").read_text(encoding="utf-8"))
analysis = json.loads((VOICE / "analysis.json").read_text(encoding="utf-8"))
pick_file = VOICE / "pick.json"
pick = json.loads(pick_file.read_text()) if pick_file.exists() else {}
parts, timeline, t, sr = [], [], LEAD, None
for s in script["sentences"]:
    name = f"{s['id']}_t{pick[s['id']]}.wav" if s["id"] in pick else analysis[s["id"]][0]["file"]
    audio, sr = sf.read(str(VOICE / "takes" / name))
    loud = np.where(np.abs(audio) > 10 ** (-42 / 20) * np.abs(audio).max())[0]
    a, b = max(0, loud[0] - int(0.02 * sr)), min(len(audio), loud[-1] + int(0.06 * sr))
    clip = audio[a:b].copy()
    fade = int(0.01 * sr)
    clip[:fade] *= np.linspace(0, 1, fade); clip[-fade:] *= np.linspace(1, 0, fade)
    words = next(x for x in analysis[s["id"]] if x["file"] == name)["words"]
    off = t - a / sr
    timeline.append({"id": s["id"], "take": name, "start": round(t, 3), "end": round(t + len(clip) / sr, 3),
                     "words": [{"w": w["w"], "start": round(w["start"] + off, 3), "end": round(w["end"] + off, 3)} for w in words]})
    parts += [clip, np.zeros(int(s["pause"] * sr))]
    t += len(clip) / sr + s["pause"]
out = np.concatenate([np.zeros(int(LEAD * sr))] + parts)
sf.write(str(VOICE / "narration.wav"), out, sr)
(VOICE / "timeline.json").write_text(json.dumps(timeline, ensure_ascii=False, indent=1), encoding="utf-8")
for x in timeline:
    print(x["id"], x["take"], x["start"], x["end"])
print("total", round(len(out) / sr, 3), "sr", sr)
