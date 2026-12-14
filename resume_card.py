"""Survivor Card: resume at a glance. UI only, nothing leaves the session."""
import re
from html import escape

import streamlit as st

CSS = """
.sc { background: linear-gradient(160deg, #101715F2, #174D35E6); border: 1px solid #B7F774; border-radius: 20px;
      padding: 1.5rem; color: #EAF2EA; font-family: 'Share Tech Mono', Consolas, monospace;
      box-shadow: 0 0 34px #B7F77433; animation: scin .6s ease-out; transition: .2s; }
.sc:hover { transform: translateY(-4px); box-shadow: 0 0 46px #B7F77466; }
@keyframes scin { from { opacity: 0; transform: translateY(18px); } }
.sc .id { display: flex; gap: 1rem; align-items: center; }
.sc .av { width: 68px; height: 68px; flex: none; border-radius: 16px; background: #B7F774; color: #070A09;
          display: grid; place-items: center; font: 900 1.6rem 'Orbitron', sans-serif; }
.sc .nm { font: 900 1.5rem 'Orbitron', 'Segoe UI', sans-serif; overflow-wrap: anywhere; }
.sc .role { color: #8BD8FF; }
.sc .sec { margin: 1.1rem 0 .45rem; color: #FF9B45; font-size: .75rem; letter-spacing: .15em; border-bottom: 1px dashed #B7F77444; }
.sc .chip { display: inline-block; margin: 0 6px 6px 0; padding: 3px 11px; border-radius: 7px; border: 1px solid #5A6B63; font-size: .82rem; }
.sc .hit { background: #B7F774; border-color: #B7F774; color: #070A09; }
.sc ul { margin: 0; padding-left: 1.1rem; }
.sc li, .sc p { font-size: .9rem; margin: 0 0 .3rem; overflow-wrap: anywhere; }
@media (prefers-reduced-motion: reduce) { .sc { animation: none; } }
"""


def _lines(text, limit):
    return [line.strip(" -*\u2022") for line in text.splitlines() if line.strip(" -*\u2022")][:limit]


def _in_job(skill, job):
    return bool(re.search(rf"(?<![\w+#]){re.escape(skill)}(?![\w+#])", job, re.I))


def _card(d):
    skills = list(dict.fromkeys(s.strip() for s in d["skills"].split(",") if s.strip()))
    hits = [s for s in skills if d["job"] and _in_job(s, d["job"])]
    skills.sort(key=lambda s: s not in hits)  # job matches go first
    initials = "".join(w[0] for w in d["name"].split()[:2]).upper() or "?"

    def section(title, body):
        return f'<div class="sec">{title}</div>{body}' if body else ""

    def bullets(items):
        return "<ul>" + "".join(f"<li>{escape(i)}</li>" for i in items) + "</ul>" if items else ""

    chips = "".join(f'<span class="chip{" hit" if s in hits else ""}">{escape(s)}</span>' for s in skills)
    match = (f"<p>{len(hits)} of your {len(skills)} skills appear in this job description.</p>"
             if d["job"] and skills else "")
    return (f'<div class="sc"><div class="id"><div class="av">{escape(initials)}</div><div>'
            f'<div class="nm">{escape(d["name"])}</div><div class="role">{escape(d["role"])}</div>'
            f'<div>{escape(d["edu"])}</div></div></div>'
            + section("PROFILE", f'<p>{escape(d["about"])}</p>' if d["about"] else "")
            + section("ARSENAL", chips + match)
            + section("TOP WINS", bullets(_lines(d["wins"], 3)))
            + section("MISSIONS", bullets(_lines(d["projects"], 2)))
            + section("COMMS", f'<p>{escape(d["contact"])}</p>' if d["contact"] else "")
            + "</div>")


def render():
    st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)
    st.title("Survivor Card \U0001FAAA")
    st.write("Your whole resume, readable before the recruiter's coffee cools.")
    saved = st.session_state.get("resume", {})
    left, right = st.columns([1, 1.1], gap="large")

    with left, st.form("resume_form"):
        tabs = st.tabs(["Profile", "Skills", "Wins", "Target job"])
        data = {}

        def field(tab, key, label, hint, area=False):
            widget = tab.text_area if area else tab.text_input
            data[key] = widget(label, value=saved.get(key, ""), placeholder=hint).strip()

        field(tabs[0], "name", "Full name", "Your name")
        field(tabs[0], "role", "Role you want", "Software Engineering Intern")
        field(tabs[0], "edu", "College, degree, year", "College, B.Tech CSE, 2nd year")
        field(tabs[0], "about", "About you (2 lines)", "What you build and what you're after", True)
        field(tabs[0], "contact", "Contact and links", "email | GitHub | LinkedIn")
        field(tabs[1], "skills", "Skills, separated by commas", "Python, C++, SQL", True)
        field(tabs[2], "wins", "Achievements, one per line (top 3 shown)", "Your best one first", True)
        field(tabs[2], "projects", "Projects, one per line (top 2 shown)", "Project name: what it does", True)
        field(tabs[3], "job", "Paste the job description (optional)", "Matching skills light up", True)
        if st.form_submit_button("Forge my card", type="primary"):
            st.session_state["resume"] = saved = data

    with right:
        if not saved.get("name"):
            st.info("No ID yet. Add at least your name, then forge your card.")
            return
        card = _card(saved)
        st.markdown(card, unsafe_allow_html=True)
        page = (f"<!doctype html><meta charset='utf-8'><title>Survivor Card</title><style>{CSS}"
                "body{background:#070A09;max-width:640px;margin:2rem auto;padding:0 16px}"
                "*{-webkit-print-color-adjust:exact;print-color-adjust:exact}</style>" + card)
        st.download_button("Download card", page, "survivor_card.html", "text/html")
