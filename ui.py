"""COD ALMIGHTY: UI/UX only. No backend logic lives here."""
import random
from urllib.parse import quote

import streamlit as st

PAGES = ["Dashboard", "Find Internships", "Saved", "Profile"]
ICONS = {"Dashboard": "🏠", "Find Internships": "🎯", "Saved": "🔖", "Profile": "🪖"}


def _uri(svg):
    return "data:image/svg+xml," + quote(svg)


def _svg(box, body):
    return f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='{box}'>{body}</svg>"


# ---------- original artwork ----------
def _rain():
    rng = random.Random(7)  # fixed seed: same pattern on every rerun
    text = "".join(
        f"<text x='{x}' y='{y}' fill='#B7F774' opacity='{rng.choice((.12, .25, .5))}'>{rng.choice('01/#$%*+=')}</text>"
        for x in range(8, 400, 28) for y in range(16, 400, 22) if rng.random() > .45)
    return _svg("0 0 400 400", f"<g font-family='monospace' font-size='14'>{text}</g>").replace(
        "viewBox", "width='400' height='400' viewBox")


CITY = _svg("0 0 600 200",
    "<path fill='#040605' d='M0 200V110l30-8 8 20 22-6V60l18 10 10-22 20 8v90h34V95h26l12-30 8 34h22v60h30V40l14 12 12-20 6 30 18-6v100h40v-70l40 14v-30l16-6 8 22h24v78h30V75l22 8 14-18v60h30v-25l36 10v90z'/>"
    "<path fill='#FF9B45' d='M70 100h6v9h-6zM262 80h6v9h-6zM520 105h6v9h-6z'/>"
    "<path fill='#B7F774' d='M86 125h6v9h-6zM278 110h6v9h-6zM418 140h6v9h-6z'/>").replace(
        "viewBox", "width='600' height='200' viewBox")

HERO = _svg("0 0 300 380",
    "<defs><linearGradient id='s' x1='0' y1='0' x2='1' y2='1'><stop stop-color='#78C850'/><stop offset='1' stop-color='#174D35'/></linearGradient>"
    "<linearGradient id='m' x1='0' y1='0' x2='0' y2='1'><stop stop-color='#5A6B63'/><stop offset='1' stop-color='#1B2421'/></linearGradient>"
    "<radialGradient id='e'><stop stop-color='#fff'/><stop offset='.35' stop-color='#8BD8FF'/><stop offset='1' stop-color='#20577F'/></radialGradient></defs>"
    "<ellipse cx='150' cy='358' rx='125' ry='18' fill='#B7F774' opacity='.18'/><ellipse cx='150' cy='356' rx='92' ry='11' fill='#303B36'/>"
    # backpack and antenna
    "<rect x='52' y='190' width='60' height='95' rx='16' fill='#843D25'/><path d='M66 190V95' stroke='#5A6B63' stroke-width='6'/><circle cx='66' cy='92' r='9' fill='#F04444'/>"
    # legs and boots
    "<path fill='#303B36' d='M108 270h34v60h-34zM160 270h34v60h-34z'/><path fill='#D9682E' d='M94 322h52v32H94zM156 322h52v32h-52z'/>"
    # body, arms, belt
    "<rect x='92' y='188' width='118' height='100' rx='34' fill='url(#s)'/>"
    "<rect x='62' y='200' width='38' height='78' rx='19' fill='url(#s)' transform='rotate(14 81 239)'/>"
    "<rect x='202' y='196' width='38' height='78' rx='19' fill='url(#s)' transform='rotate(-24 221 235)'/>"
    "<rect x='92' y='258' width='118' height='16' fill='#1B2421'/><rect x='138' y='254' width='26' height='24' rx='5' fill='#FFD18A'/>"
    # lantern
    "<circle cx='250' cy='272' r='34' fill='#B7F774' opacity='.2'/><rect x='236' y='258' width='28' height='38' rx='8' fill='#B7F774' stroke='#1B2421' stroke-width='5'/>"
    # oversized helmeted head, goggles, respirator
    "<circle cx='150' cy='120' r='88' fill='url(#m)'/><path d='M62 112a88 88 0 01176 0l-20-12H82z' fill='url(#s)'/>"
    "<rect x='76' y='100' width='148' height='48' rx='24' fill='#070A09'/><circle cx='115' cy='124' r='19' fill='url(#e)'/><circle cx='185' cy='124' r='19' fill='url(#e)'/>"
    "<path d='M112 162h76l-14 38h-48z' fill='#1B2421'/><circle cx='106' cy='180' r='18' fill='#303B36' stroke='#B7F774' stroke-width='4'/><circle cx='194' cy='180' r='18' fill='#303B36' stroke='#B7F774' stroke-width='4'/>"
    "<path d='M136 176h28M136 187h28' stroke='#B7F774' stroke-width='4'/>")

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@600;900&family=Share+Tech+Mono&display=swap');
.stApp { background: radial-gradient(ellipse at 50% 35%, #174D35 0%, #101715 45%, #070A09 80%) fixed; }
.stApp p, .stApp label, .stApp input, .stApp button, .card { font-family: 'Share Tech Mono', Consolas, monospace; }
.stApp h1, .stApp h2, .stApp h3, .title { font-family: 'Orbitron', 'Segoe UI', sans-serif; color: #EAF2EA; }
[data-testid="stHeader"] { background: transparent; }
[data-testid="stSidebar"] { background: #070A09EE; border-right: 1px solid #B7F77455; }
[data-testid="stMain"] .block-container { position: relative; z-index: 2; max-width: 1200px; padding-bottom: 130px; }
.stButton > button { width: 100%; border-radius: 10px; border: 1px solid #B7F774; text-transform: uppercase; }
.stButton > button:hover { box-shadow: 0 0 22px #B7F774AA; }
.stButton > button[kind="primary"], .stButton > button[kind="primary"] p { color: #070A09; }
[data-baseweb="input"], [data-baseweb="select"] > div { border: 1px solid #303B36 !important; border-radius: 8px; }

.card, .chip { background: #101715D9; border: 1px solid #B7F77440; backdrop-filter: blur(10px); }
.card { border-radius: 18px; padding: 1rem 1.2rem; margin-bottom: .6rem; color: #EAF2EA; box-shadow: 0 10px 30px #0008; }
.tag { font-size: .72rem; padding: 2px 10px; border-radius: 6px; color: #070A09; }
.title { font-size: 1.05rem; margin: .5rem 0; }
.bar { height: 9px; background: #303B36; border-radius: 9px; margin: .25rem 0 .6rem; overflow: hidden; }
.bar span { display: block; height: 100%; border-radius: 9px; }
.row { display: flex; justify-content: space-between; font-size: .85rem; }
.top { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: .6rem; margin-bottom: 1rem; }
.chips { display: flex; gap: .6rem; }
.chip { border-radius: 14px; padding: .4rem 1.1rem; font-family: 'Share Tech Mono', monospace; color: #B5C2B8; font-size: .75rem; }
.chip b { display: block; font-size: 1.15rem; }
.mascot { display: block; width: 100%; max-width: 330px; margin: 0 auto -40px; animation: float 3s ease-in-out infinite alternate; }
@keyframes float { to { translate: 0 -12px; } }
.node { display: flex; align-items: center; gap: .6rem; padding: .45rem 0; }
.dot { width: 14px; height: 14px; border-radius: 50%; border: 2px solid #5A6B63; }
.dot.on { background: #B7F774; border-color: #B7F774; box-shadow: 0 0 10px #B7F774; }

.fx { position: fixed; inset: 0; pointer-events: none; overflow: hidden; z-index: 0; }
.fx i { position: absolute; display: block; }
.rain { inset: -400px 0 0 0; background: url("__RAIN__"); animation: rain 14s linear infinite; opacity: .55; }
@keyframes rain { to { translate: 0 400px; } }
.scan { inset: 0; background: repeating-linear-gradient(0deg, transparent 0 3px, #0004 3px 4px); }
.city { left: 0; right: 0; bottom: 0; height: 200px; background: url("__CITY__") repeat-x bottom; }
.meteor { width: 160px; height: 2px; top: -20px; rotate: -35deg;
          background: linear-gradient(90deg, #FFD18A, #FF9B45, transparent); animation: fall 7s linear infinite; }
@keyframes fall { 0% { translate: 0 0; opacity: 0; } 8% { opacity: 1; } 45%, 100% { translate: -600px 420px; opacity: 0; } }
@media (prefers-reduced-motion: reduce) { .stApp * { animation: none !important; } .meteor { display: none !important; } }
"""


def apply_theme():
    css = CSS.replace("__RAIN__", _uri(_rain())).replace("__CITY__", _uri(CITY))
    meteors = "".join(f'<i class="meteor" style="left:{x}%;animation-delay:{d}s"></i>'
                      for x, d in ((45, 0), (75, 2.5), (100, 4.5)))
    st.markdown(f'<style>{css}</style><div class="fx"><i class="rain"></i>{meteors}'
                '<i class="city"></i><i class="scan"></i></div>', unsafe_allow_html=True)


def _go(page):
    st.session_state["page"] = page


def sidebar(pages=PAGES):
    with st.sidebar:
        st.markdown("## ☢️ COD ALMIGHTY")
        st.caption("> SYSTEM ONLINE. The job market ended. You survived.")
        return st.radio("Menu", pages, key="page", label_visibility="collapsed",
                        format_func=lambda p: f"{ICONS.get(p, '•')}  {p}")


def _html(markup):
    st.markdown(markup, unsafe_allow_html=True)


def _bar(label, value, goal, colour):
    return (f'<div class="row"><span>{label}</span><span>{value} / {goal}</span></div>'
            f'<div class="bar"><span style="width:{100 * value / goal:.0f}%;background:{colour}"></span></div>')


def dashboard():
    prefs = st.session_state.get("search_preferences", {})
    # (key, title, tag, goal, colour) - progress comes only from the user's real choices
    quests = [("skills", "Arm Yourself", "SKILLS", 5, "#B7F774"),
              ("domains", "Claim Your Zones", "DOMAINS", 2, "#8BD8FF"),
              ("companies", "Lock Targets", "COMPANIES", 3, "#FF9B45")]
    done = [min(len(prefs.get(key, [])), goal) for key, _, _, goal, _ in quests]
    cleared = sum(n == q[3] for n, q in zip(done, quests))
    xp = sum(round(100 * n / q[3]) for n, q in zip(done, quests))

    chips = "".join(f'<div class="chip">{k}<b style="color:{c}">{v}</b></div>' for k, v, c in
                    (("XP", f"{xp}/300", "#FF9B45"), ("QUESTS", f"{cleared}/3", "#8BD8FF"),
                     ("LEVEL", cleared + 1, "#B7F774")))
    _html(f'<div class="top"><h2>HEY, SURVIVOR</h2><div class="chips">{chips}</div></div>')

    left, mid, right = st.columns([1.15, 1.4, 1.05])
    with left:
        st.markdown("### Today's Quests")
        for n, (key, title, tag, goal, colour) in zip(done, quests):
            _html(f'<div class="card"><span class="tag" style="background:{colour}">{tag}</span>'
                  f'<div class="title">{title}</div>{_bar("Progress", n, goal, colour)}</div>')
    with mid:
        _html(f'<img class="mascot" src="{_uri(HERO)}" alt="Survivor mascot with goggles and lantern">')
        _html('<div class="card">' + _bar("⚡ XP", xp, 300, "#B7F774")
              + _bar("🛡️ Quests cleared", cleared, 3, "#8BD8FF") + "</div>")
        st.button("Scan for internships →", type="primary", on_click=_go, args=("Find Internships",))
    with right:
        st.markdown("### Your Journey")
        stops = [("Base Camp", True), ("Gear Vault", done[0] == 5),
                 ("Zone Map", done[1] == 2), ("Target Tower", done[2] == 3)]
        _html('<div class="card">' + "".join(
            f'<div class="node"><span class="dot{" on" if on else ""}"></span>{name}</div>'
            for name, on in stops) + "</div>")
        _html('<div class="card" style="border-color:#F0444488"><span class="tag" style="background:#FF7777">ALERT</span>'
              '<div class="title">No signal yet</div>Run a search to scan the wasteland.</div>')