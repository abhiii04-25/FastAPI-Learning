"""Student Registry for main.py.  Run:  python -m streamlit run registry.py"""
import html
import time

import pandas as pd
import requests
import streamlit as st

st.set_page_config(page_title="Student Registry", page_icon="📘", layout="wide")

GRADES = {"A+": "#8fcfb5", "A": "#6aa891", "B": "#b6c27f", "C": "#dfa95f", "F": "#ef8a74"}
ss = st.session_state
ss.setdefault("log", [])
ss.setdefault("page", 1)
ss.setdefault("focus", None)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Instrument+Serif:ital@0;1&display=swap');
.stApp {background:#111110; color:#edebe4}
[data-testid="stSidebar"] {background:#191917}
p, label, input, button {font-family:"Geist",system-ui,sans-serif !important}
.title, .big, .name {font-family:"Instrument Serif",serif; color:#edebe4}
.title {font-size:54px; line-height:1} .title em {color:#8fcfb5}
.muted {color:#8b877c; font-size:13px}
.cards {display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:14px; margin:24px 0 10px}
.card {background:#191917; border:1px solid #2a2824; border-radius:14px; padding:18px 20px}
.big {font-size:40px} .name {font-size:32px}
.bar {display:flex; gap:2px; height:8px; margin:18px 0 12px}
.req {font-family:monospace; font-size:12px; background:#191917; border:1px solid #2a2824; border-radius:10px; padding:10px 14px}
.ring {width:80px; height:80px; border-radius:50%; display:grid; place-items:center; margin:12px 0}
.ring div {width:66px; height:66px; border-radius:50%; background:#191917; display:grid; place-items:center; font-size:24px}
.stButton button {border-radius:10px}
</style>""", unsafe_allow_html=True)


def grade(m):
    return "A+" if m >= 90 else "A" if m >= 80 else "B" if m >= 70 else "C" if m >= 60 else "F"


def api(method, path, **kw):
    start = time.perf_counter()
    try:
        r = requests.request(method, ss.get("base", "http://127.0.0.1:8000").rstrip("/") + path, timeout=8, **kw)
    except requests.RequestException:
        raise RuntimeError("Can't reach the API. Run: python -m uvicorn main:app --reload")
    ss.log.insert(0, {"method": method, "path": r.request.path_url, "status": r.status_code,
                      "ms": round((time.perf_counter() - start) * 1000)})
    del ss.log[50:]
    if not r.ok:
        try:
            raise RuntimeError(str(r.json()["detail"]))
        except (ValueError, KeyError):
            raise RuntimeError(r.reason)
    return r.json()


def rows_of(data):
    return [{**v, "id": k} for k, v in data.items()] if isinstance(data, dict) else data


def send(method, path, msg, **kw):
    try:
        api(method, path, **kw)
    except RuntimeError as e:
        st.error(str(e))
        return
    ss.msg = msg
    st.rerun()


@st.dialog("Student details", width="large")
def edit_form(s=None):
    v = s or {"id": "", "name": "", "email": "", "course": "", "age": 20, "marks": 75}
    with st.form("f", border=False):
        sid = st.text_input("Student ID", v["id"], disabled=bool(s))
        name = st.text_input("Full name", v["name"])
        email = st.text_input("Email", v["email"])
        course = st.text_input("Course", v["course"])
        age = st.number_input("Age", 1, 99, int(v["age"]))
        marks = st.number_input("Marks", 0.0, 100.0 if s else 99.9, float(v["marks"]))
        if st.form_submit_button("Save", type="primary"):
            body = dict(name=name.strip(), email=email.strip(), course=course.strip(), age=age, marks=marks)
            if s:
                send("PUT", f"/update_student/{s['id']}", "Student updated", json=body)
            else:
                send("POST", "/create_student", f"Created {name} · grade {grade(marks)}",
                     json={"id": sid.strip(), **body})


@st.dialog("Delete student?")
def delete_form(s):
    st.write(f"This permanently removes {s['name']} ({s['id']}).")
    if st.button("Delete", type="primary"):
        ss.focus = None
        send("DELETE", f"/delete/{s['id']}", "Student deleted")


if "msg" in ss:
    st.toast(ss.pop("msg"), icon="✅")

with st.sidebar:
    st.text_input("API base URL", "http://127.0.0.1:8000", key="base")
    status = st.empty()
    st.button("↻ Refresh", width="stretch")
    find = st.text_input("Quick find", placeholder="S001")
    open_it = st.button("Open profile", width="stretch")

h1, h2 = st.columns([4, 1], vertical_alignment="bottom")
h1.markdown('<div class="title">Student <em>Registry</em></div>'
            '<div class="muted">A front desk for your FastAPI student records.</div>', unsafe_allow_html=True)
if h2.button("＋ New student", type="primary", width="stretch"):
    edit_form()

try:
    everyone = rows_of(api("GET", "/students"))
except RuntimeError as e:
    status.error("Offline")
    st.error(str(e))
    st.stop()

by_id = {s["id"]: s for s in everyone}
n = len(everyone)
courses = sorted({s["course"] for s in everyone})
status.success(f"Connected · {n} students")
if open_it:
    if find.strip() in by_id:
        ss.focus = find.strip()
    else:
        st.sidebar.error("Student ID not found")

avg = sum(s["marks"] for s in everyone) / n if n else 0
if n:
    top = max(everyone, key=lambda s: s["marks"])
    counts = {g: sum(grade(s["marks"]) == g for s in everyone) for g in GRADES}
    bar = "".join(f'<span style="flex:{c};background:{GRADES[g]}"></span>' for g, c in counts.items() if c)
    legend = " &nbsp; ".join(f'<span style="color:{GRADES[g]}">■</span> {g} {c}' for g, c in counts.items())
    passing = sum(s["marks"] >= 60 for s in everyone)
    cards = [("STUDENTS", n, f"across {len(courses)} courses · avg age {sum(s['age'] for s in everyone) / n:.1f}"),
             ("CLASS AVERAGE", f"{avg:.1f}", f"{passing} of {n} passing (60+)"),
             ("TOP SCORER", f"{top['marks']:g}", html.escape(f"{top['name']} · {top['course']}"))]
    st.markdown('<div class="cards">' + "".join(
        f'<div class="card"><div class="muted">{a}</div><div class="big">{b}</div><div class="muted">{c}</div></div>'
        for a, b, c in cards)
        + f'<div class="card"><div class="muted">GRADE SPREAD</div><div class="bar">{bar}</div>'
          f'<div class="muted">{legend}</div></div></div>', unsafe_allow_html=True)

roster, insights, activity = st.tabs(["Roster", "Insights", "Activity"])

with roster:
    a, b = st.columns([3, 1])
    q = a.text_input("Search", placeholder="🔍 Search by name, email or ID…", label_visibility="collapsed").lower()
    size = b.selectbox("Rows", [5, 10, 20, 50], 1, format_func=lambda x: f"{x} per page",
                       label_visibility="collapsed")
    course = st.pills("Course", courses, label_visibility="collapsed")
    a, b, c = st.columns([1.6, 1, 2])
    sort = a.segmented_control("Sort by", ["Marks", "Name", "Age"])
    order = b.segmented_control("Order", ["↑ Asc", "↓ Desc"], default="↑ Asc", disabled=not sort)
    low, high = c.slider("Marks range", 0, 100, (0, 100))
    desc = order == "↓ Desc"

    try:
        if sort in ("Name", "Age"):
            rows = rows_of(api("GET", "/sort", params={"sort_by": sort.lower(), "order": "desc" if desc else "asc"}))
        else:
            rows = list(everyone)
            if sort:  # /sort has no marks field
                rows.sort(key=lambda s: s["marks"], reverse=desc)
        if course:
            allowed = api("GET", "/filter", params={"course": course})
            rows = [r for r in rows if r["id"] in allowed]
    except RuntimeError as e:
        st.error(str(e))
        rows = []
    rows = [r for r in rows if low <= r["marks"] <= high
            and q in f"{r['name']} {r['email']} {r['id']}".lower()]

    last = ss.log[0]
    st.markdown(f'<div class="req">{last["method"]} {html.escape(last["path"])} &nbsp; '
                f'{last["status"]} · {last["ms"]} ms</div>', unsafe_allow_html=True)

    pages = max(1, -(-len(rows) // size))
    ss.page = min(ss.page, pages)
    shown = rows[(ss.page - 1) * size: ss.page * size]
    left, right = st.columns([2.3, 1], gap="large")
    with left:
        if shown:
            df = pd.DataFrame(shown)
            df["grade"] = df["marks"].apply(grade)
            event = st.dataframe(
                df[["id", "name", "course", "age", "marks", "grade"]], hide_index=True, width="stretch",
                on_select="rerun", selection_mode="single-row",
                key=f"t_{q}_{course}_{sort}_{order}_{low}_{high}_{size}_{ss.page}",
                column_config={"marks": st.column_config.ProgressColumn(
                    "marks", min_value=0, max_value=100, format="%.0f")})
            if event.selection.rows and event.selection.rows[0] < len(shown):
                ss.focus = shown[event.selection.rows[0]]["id"]
        else:
            st.info("No matching students.")
        p1, p2, p3 = st.columns([1, 2, 1])
        if p1.button("← Prev", disabled=ss.page <= 1):
            ss.page -= 1
            st.rerun()
        p2.caption(f"{len(rows)} students · page {ss.page} of {pages}")
        if p3.button("Next →", disabled=ss.page >= pages):
            ss.page += 1
            st.rerun()
    with right:
        s = by_id.get(ss.focus)
        if s:
            g, m = grade(s["marks"]), s["marks"]
            rank = 1 + sum(x["marks"] > m for x in everyone)
            st.markdown(
                f'<div class="card"><div class="muted">{html.escape(s["id"])}</div>'
                f'<div class="name">{html.escape(s["name"])}</div>'
                f'<div class="ring" style="background:conic-gradient({GRADES[g]} {m}%,#2a2824 0)"><div>{m:g}</div></div>'
                f'<p>Grade {g} · #{rank} of {n}<br>Course: {html.escape(s["course"])}<br>Age: {s["age"]}<br>'
                f'{html.escape(s["email"])}</p><div class="muted">vs class average: {m - avg:+.1f}</div></div>',
                unsafe_allow_html=True)
            a, b = st.columns(2)
            if a.button("Edit", width="stretch"):
                edit_form(s)
            if b.button("Delete", width="stretch"):
                delete_form(s)
        else:
            st.info("Select a row or use Quick find.")

with insights:
    if n:
        df = pd.DataFrame(everyone)
        a, b = st.columns(2)
        a.subheader("Average marks by course")
        a.bar_chart(df.groupby("course")["marks"].mean(), color="#8fcfb5")
        b.subheader("Grade distribution")
        b.bar_chart(pd.Series(counts, name="students"), color="#dfa95f")

with activity:
    st.dataframe(pd.DataFrame(ss.log), hide_index=True, width="stretch")