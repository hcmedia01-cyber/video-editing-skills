"""Generate <hyperframes project>/index.html from plan.json and template.tpl.
Run: python3 build.py <job>
Shots, subtitles and tags follow the narration clock (voice/timeline.json)."""
import json, sys
from html import escape
from pathlib import Path

JOB = Path(sys.argv[1])
OUT = JOB / "hyperframes"
TEMPLATE = OUT / "template.tpl"
plan = json.loads((JOB / "plan.json").read_text(encoding="utf-8"))

END = plan["end"]
XF = plan.get("xf", 0.27)  # dissolve length into each shot (s)
SHOTS = plan["shots"]       # [start on final clock, clip name in assets/, in-point, (card top px for landscape)]
SUBS = plan["subs"]         # [start, text]; **text** shows in gold
TAGS = plan["tags"]         # [start, end, text]
TITLE, TITLE_END = plan["title"], plan["title_end"]
END_CARD = plan["end_card"]
VO_START, VO_END = plan["vo_start"], plan["vo_end"]


def r(x):
    return round(x, 3)


def rich(text):
    parts = text.split("**")
    return "".join(f'<span class="hl">{escape(p)}</span>' if i % 2 else escape(p) for i, p in enumerate(parts))


def lane(points):
    return escape(json.dumps({"version": 1, "lanes": [{"target": "volume", "points": [{"t": r(t), "v": v} for t, v in points]}]}))


html, js = [], []

# ---- footage: each shot overlaps the previous one by XF and dissolves in ----
for i, (a, v, t, *card) in enumerate(SHOTS):
    nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    fade = i > 0
    start = a - XF if fade else a
    dur = nxt - start
    timing = (f'data-start="{r(start)}" data-duration="{r(dur)}" data-media-start="{r(t - XF if fade else t)}" '
              f'data-track-index="{i % 2}"')
    if card:
        # Landscape footage: sharp framed card over a blurred, darkened copy of itself.
        html.append(
            f'<div class="shotwrap" id="w{i}" style="z-index:{i + 1}">'
            f'<video id="shot{i}" class="clip shot shot-bg" src="assets/{v}.mp4" muted playsinline {timing}></video>'
            f'<div class="card" id="card{i}" style="top:{card[0]}px">'
            f'<video id="shot{i}c" class="clip card-vid" src="assets/{v}.mp4" muted playsinline {timing}></video>'
            f'</div></div>'
        )
        js.append(f'tl.fromTo("#card{i}", {{scale: 0.97}}, {{scale: 1, duration: 0.6, ease: "power2.out"}}, {r(start)});')
    else:
        html.append(
            f'<div class="shotwrap" id="w{i}" style="z-index:{i + 1}">'
            f'<video id="shot{i}" class="clip shot" src="assets/{v}.mp4" muted playsinline {timing}></video></div>'
        )
    js.append(f'tl.fromTo("#w{i}", {{scale: 1.02}}, {{scale: 1.07, duration: {r(dur)}, ease: "none"}}, {r(start)});')
    if fade:
        js.append(f'tl.fromTo("#w{i}", {{opacity: 0}}, {{opacity: 1, duration: {XF}, ease: "none"}}, {r(start)});')

# ---- title card (hook) ----
PRICE = "".join(f"<b>{escape(p)}</b>" if i % 2 else escape(p) for i, p in enumerate(TITLE["price"].split("**")))
html.append(
    f'<div id="title" class="clip overlay" data-start="0" data-duration="{TITLE_END}" data-track-index="20">'
    '<div class="title-shade"></div><div class="title-inner">'
    f'<div class="t-eyebrow" id="t-eyebrow">{escape(TITLE["eyebrow"])}</div>'
    f'<div class="t-big" id="t-big">{escape(TITLE["big"])}</div>'
    '<div class="t-divider" id="t-divider"><span class="t-line"></span><span class="t-diamond"></span><span class="t-line"></span></div>'
    f'<div class="t-sub" id="t-sub">{escape(TITLE["sub"])}</div>'
    f'<div class="t-price-row"><div class="t-price" id="t-price">{PRICE}</div></div>'
    "</div></div>"
)
js += [
    'tl.fromTo("#t-eyebrow", {opacity: 0, y: 14}, {opacity: 1, y: 0, duration: 0.8, ease: "power2.out"}, 0.1);',
    'tl.fromTo("#t-big", {opacity: 0, y: 30, scale: 1.06}, {opacity: 1, y: 0, scale: 1, duration: 1.0, ease: "power3.out"}, 0.25);',
    'tl.fromTo("#t-divider", {opacity: 0, scaleX: 0}, {opacity: 1, scaleX: 1, duration: 0.7, ease: "power2.out"}, 0.7);',
    'tl.fromTo("#t-sub", {opacity: 0, y: 16}, {opacity: 1, y: 0, duration: 0.7, ease: "power3.out"}, 0.95);',
    'tl.fromTo("#t-price", {opacity: 0, y: 16}, {opacity: 1, y: 0, duration: 0.7, ease: "power3.out"}, 1.25);',
    f'tl.to("#title .title-inner, #title .title-shade", {{opacity: 0, duration: 0.3, ease: "none"}}, {r(TITLE_END - 0.3)});',
]

# ---- chapter tags ----
for i, (a, b, text) in enumerate(TAGS):
    html.append(
        f'<div id="tag{i}" class="clip tag" data-start="{a}" data-duration="{r(b - a)}" data-track-index="21">{escape(text)}</div>'
    )
    js.append(f'tl.fromTo("#tag{i}", {{opacity: 0, x: -16}}, {{opacity: 1, x: 0, duration: 0.3, ease: "power2.out"}}, {a});')

# ---- subtitles ----
for i, (a, text) in enumerate(SUBS):
    b = SUBS[i + 1][0] if i + 1 < len(SUBS) else plan["sub_end"]
    html.append(
        f'<div id="sub{i}" class="clip sub" data-start="{a}" data-duration="{r(b - a)}" data-track-index="22">{rich(text)}</div>'
    )
    js.append(f'tl.fromTo("#sub{i}", {{opacity: 0}}, {{opacity: 1, duration: 0.13, ease: "none"}}, {a});')

# ---- end card ----
html.append(
    f'<div id="endcard" class="clip overlay" data-start="{END_CARD}" data-duration="{r(END - END_CARD)}" data-track-index="23">'
    '<div class="rule end-rule" id="end-rule"></div>'
    f'<div class="end-big" id="end-big">{escape(plan["end_text"])}</div>'
    '<div class="phone" id="end-phone"><svg viewBox="0 0 24 24"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 '
    "11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 "
    f'3.57a1 1 0 0 1-.25 1z"/></svg><span>{escape(plan["phone"])}</span></div></div>'
)
js += [
    f'tl.fromTo("#end-rule", {{scaleX: 0}}, {{scaleX: 1, duration: 0.5, ease: "power2.out"}}, {END_CARD});',
    f'tl.fromTo("#end-big", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.5, ease: "power3.out"}}, {END_CARD + 0.05});',
    f'tl.fromTo("#end-phone", {{opacity: 0, x: -30}}, {{opacity: 1, x: 0, duration: 0.5, ease: "back.out(1.6)"}}, {END_CARD + 0.3});',
]

# ---- logo (whole video) ----
logo = plan["logo"]
html.append(
    f'<div id="logo" class="clip overlay" data-start="0" data-duration="{END}" data-track-index="24">'
    f'<div class="logo" id="logo-box"><div class="logo-bar"></div><div><div class="logo-main">{escape(logo["main"])}</div>'
    f'<div class="logo-sub">{escape(logo["sub"])}</div></div></div></div>'
)
js.append('tl.fromTo("#logo-box", {opacity: 0}, {opacity: 1, duration: 0.5, ease: "none"}, 0);')

# ---- audio: music ducks under the voice, a wave bed under the hook ----
loud, duck = plan.get("music_loud", 0.28), plan.get("music_duck", 0.04)
html.append(
    f'<audio id="music" src="assets/music.wav" data-start="0" data-duration="{END}" data-track-index="10" data-volume="1" '
    f'data-automation="{lane([(0, loud), (VO_START - 0.3, loud), (VO_START, duck), (VO_END, duck), (VO_END + 0.6, loud), (END - 2.5, loud), (END, 0)])}"></audio>'
)
html.append(f'<audio id="narration" src="assets/narration.wav" data-start="0" data-track-index="11" data-volume="1"></audio>')
if (OUT / "assets/waves.wav").exists():
    html.append(
        f'<audio id="waves" src="assets/waves.wav" data-start="0" data-duration="2.6" data-track-index="12" data-volume="1" '
        f'data-automation="{lane([(0, 0), (0.2, 0.9), (1.9, 0.9), (2.6, 0)])}"></audio>'
    )

page = TEMPLATE.read_text(encoding="utf-8")
page = page.replace("%END%", str(END)).replace("%BODY%", "\n      ".join(html)).replace("%JS%", "\n      ".join(js))
(OUT / "index.html").write_text(page, encoding="utf-8")
print(len(SHOTS), "shots,", len(SUBS), "subtitles,", len(TAGS), "tags")
