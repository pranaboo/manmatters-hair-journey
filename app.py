import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path
from datetime import date, timedelta
import uuid
import html

# =========================================================
# HAIR JOURNEY — editorial wellness experience
# Independent student prototype; not an official Man Matters app.
# =========================================================
st.set_page_config(page_title="Hair Journey | A personal care journal", page_icon="🌿", layout="wide", initial_sidebar_state="collapsed")

BASE_DIR = Path(__file__).parent
DB_PATH = BASE_DIR / "hair_journey_v2.db"
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

# Database schema is intentionally compatible with the existing app.
def get_connection():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def initialise_database():
    with get_connection() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            entry_date TEXT NOT NULL,
            entry_type TEXT NOT NULL,
            status TEXT DEFAULT '',
            notes TEXT DEFAULT '',
            photo_path TEXT DEFAULT ''
        )""")
        conn.commit()

def save_entry(entry_date, entry_type, status="", notes="", photo_path=""):
    with get_connection() as conn:
        conn.execute("INSERT INTO entries (entry_date, entry_type, status, notes, photo_path) VALUES (?, ?, ?, ?, ?)",
                     (str(entry_date), entry_type, status, notes, photo_path))
        conn.commit()

def load_entries():
    with get_connection() as conn:
        return pd.read_sql_query("SELECT * FROM entries ORDER BY entry_date DESC, id DESC", conn)

def save_uploaded_photo(uploaded_file):
    if uploaded_file is None:
        return ""
    suffix = Path(uploaded_file.name).suffix.lower()
    if suffix not in {".jpg", ".jpeg", ".png"}:
        raise ValueError("Please upload a JPG or PNG image.")
    filename = f"{uuid.uuid4().hex}{suffix}"
    destination = UPLOAD_DIR / filename
    destination.write_bytes(uploaded_file.getvalue())
    return str(destination)

initialise_database()

def callout(message, kind="info"):
    safe_message = html.escape(str(message))
    st.markdown(f"<div class='callout {kind}'>{safe_message}</div>", unsafe_allow_html=True)

# Editorial visual system inspired by the supplied luxury reference.
st.markdown(r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@400;500;600;700&display=swap');
:root{--wine:#701D2A;--wine2:#8E2938;--cream:#F5F0E8;--paper:#FFFCF7;--ink:#282522;--muted:#716A64;--line:#E5DCD1;--sage:#78856F;}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif;color:var(--ink)}
.stApp{background:var(--cream)}
.block-container{max-width:1440px;padding:1.15rem 3.2rem 3rem}
#MainMenu,footer{visibility:hidden} header[data-testid="stHeader"]{background:transparent}
h1,h2,h3{font-family:'Playfair Display',serif!important;color:var(--ink)!important;letter-spacing:-.025em}
h1{font-size:clamp(2.5rem,5vw,4.8rem)!important;line-height:1.02!important;font-weight:500!important}
h2{font-size:2.15rem!important;font-weight:500!important} h3{font-size:1.35rem!important;font-weight:600!important}
p,li,label{color:var(--ink)}
[data-testid="stCaptionContainer"] p{color:var(--muted)!important;font-size:.86rem}
/* Navigation */
div[role="radiogroup"]{gap:1.2rem;align-items:center}
div[role="radiogroup"] label{background:transparent!important;border:0!important;padding:.3rem .15rem!important;color:#554D47!important;font-size:.88rem!important}
div[role="radiogroup"] label:hover{color:var(--wine)!important}
div[role="radiogroup"] label[data-checked="true"]{color:var(--wine)!important;font-weight:700!important}
div[role="radiogroup"] input{accent-color:var(--wine)}
/* Buttons */
.stButton>button,.stFormSubmitButton>button,[data-testid="stDownloadButton"]>button{background:var(--wine)!important;color:#fff!important;border:1px solid var(--wine)!important;border-radius:4px!important;padding:.72rem 1.25rem!important;min-height:2.8rem;font-weight:700!important;letter-spacing:.02em}
.stButton>button *,.stFormSubmitButton>button *,[data-testid="stDownloadButton"]>button *{color:#fff!important;-webkit-text-fill-color:#fff!important;opacity:1!important}
.stButton>button:hover,.stFormSubmitButton>button:hover,[data-testid="stDownloadButton"]>button:hover{background:var(--wine2)!important;border-color:var(--wine2)!important}
.stButton>button:focus,.stFormSubmitButton>button:focus{box-shadow:0 0 0 .15rem #D8B8B9!important}
/* Cards, metrics, containers */
[data-testid="stMetric"]{background:var(--paper)!important;border:1px solid var(--line)!important;border-radius:4px!important;padding:1.05rem 1.2rem;box-shadow:none}
[data-testid="stMetricLabel"], [data-testid="stMetricLabel"] *{color:var(--muted)!important}
[data-testid="stMetricValue"], [data-testid="stMetricValue"] *{color:var(--wine)!important;font-family:'Playfair Display',serif!important}
[data-testid="stVerticalBlockBorderWrapper"]{background:var(--paper)!important;border:1px solid var(--line)!important;border-radius:4px!important;box-shadow:none}
div[data-testid="stForm"]{background:var(--paper)!important;padding:1.35rem;border:1px solid var(--line);border-radius:4px}
/* GLOBAL FORM CONTRAST FIX: explicitly style the visible Streamlit widgets and BaseWeb layers */
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea,
[data-testid="stDateInput"] input,
[data-testid="stNumberInput"] input,
[data-testid="stSelectbox"] input,
[data-testid="stMultiSelect"] input,
[data-baseweb="input"] input,
[data-baseweb="textarea"] textarea,
[data-baseweb="datepicker"] input,
[data-baseweb="select"] input,
input,textarea{
  background-color:#FFFCF7!important;color:#282522!important;
  -webkit-text-fill-color:#282522!important;caret-color:#701D2A!important;
  border-radius:4px!important;opacity:1!important;
}
[data-testid="stTextInput"] [data-baseweb="input"],
[data-testid="stTextArea"] [data-baseweb="textarea"],
[data-testid="stDateInput"] [data-baseweb="input"],
[data-testid="stNumberInput"] [data-baseweb="input"],
[data-baseweb="input"]>div,
[data-baseweb="textarea"]>div,
[data-baseweb="select"]>div{
  background:#FFFCF7!important;border:1px solid #CFC2B6!important;
  border-radius:4px!important;box-shadow:none!important;
}
[data-testid="stTextArea"] textarea{min-height:110px!important;line-height:1.55!important;padding:.75rem!important;}
[data-testid="stTextInput"] input::placeholder,
[data-testid="stTextArea"] textarea::placeholder,
input::placeholder,textarea::placeholder{color:#81766E!important;-webkit-text-fill-color:#81766E!important;opacity:1!important}
/* Labels, helper text and validation */
[data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] *,
[data-testid="stTextInput"] label,[data-testid="stTextArea"] label,
[data-testid="stDateInput"] label,[data-testid="stFileUploader"] label,
[data-testid="stRadio"] label,[data-testid="stSelectSlider"] label,
[data-testid="stSelectbox"] label{color:#282522!important;opacity:1!important}
[data-testid="stWidgetHelp"]{color:#716A64!important}
/* Date picker popover/calendar */
[data-baseweb="popover"], [data-baseweb="calendar"],
[data-baseweb="calendar"] *{color:#282522!important}
[data-baseweb="calendar"]{background:#FFFCF7!important}
[data-baseweb="calendar"] button{color:#282522!important}
/* Radio, slider and select slider */
[data-testid="stRadio"] [role="radiogroup"] label{color:#282522!important}
[data-testid="stRadio"] input{accent-color:var(--wine)!important}
[data-testid="stSlider"] [role="slider"], [data-testid="stSelectSlider"] [role="slider"]{background:var(--wine)!important}
[data-testid="stSlider"] [data-baseweb="slider"] div,
[data-testid="stSelectSlider"] [data-baseweb="slider"] div{border-color:var(--wine)}
/* File uploader: all nested text, drop zone and browse button */
[data-testid="stFileUploader"]{background:#FAF6F0!important;border:1px dashed #BDAA9B!important;border-radius:4px!important;padding:.75rem!important}
[data-testid="stFileUploader"] section{background:#FFFCF7!important;color:#282522!important;border:0!important}
[data-testid="stFileUploader"] section *,[data-testid="stFileUploader"] label *,
[data-testid="stFileUploader"] small,[data-testid="stFileUploader"] span{color:#282522!important;-webkit-text-fill-color:#282522!important;opacity:1!important}
[data-testid="stFileUploader"] button{background:#701D2A!important;color:#fff!important;border:1px solid #701D2A!important}
[data-testid="stFileUploader"] button *{color:#fff!important;-webkit-text-fill-color:#fff!important}
/* Alerts/callouts */
.callout{display:block!important;width:100%;box-sizing:border-box;padding:1rem 1.15rem!important;margin:.8rem 0 1.1rem!important;border:1px solid #D8C9BA!important;border-left:4px solid #701D2A!important;border-radius:5px!important;background:#FFF9F1!important;color:#282522!important;font-size:.94rem!important;line-height:1.55!important;opacity:1!important}
.callout.success{background:#F1F5EC!important;border-left-color:#526B45!important}
.callout.warning{background:#FFF4E5!important;border-left-color:#A66B22!important}
[data-testid="stAlert"]{background:#FFF9F1!important;color:#282522!important;border:1px solid #D8C9BA!important}
[data-testid="stAlert"] *{color:#282522!important}
[data-testid="stProgressBar"]>div>div{background:var(--wine)!important}
hr{border-color:var(--line)!important}
/* Editorial layout */
.kicker{font-size:.68rem;letter-spacing:.22em;text-transform:uppercase;color:var(--wine);font-weight:700;margin-bottom:.65rem}
.brandline{display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid var(--line);padding:.25rem 0 1rem;margin-bottom:1.15rem}
.brandmark{font-family:'Playfair Display',serif;font-size:1.35rem;letter-spacing:.04em;color:var(--wine)}
.brandnote{font-size:.7rem;letter-spacing:.13em;text-transform:uppercase;color:var(--muted)}
.hero{position:relative;overflow:hidden;min-height:430px;background:linear-gradient(90deg,rgba(28,20,19,.88) 0%,rgba(50,28,27,.67) 48%,rgba(50,28,27,.08) 100%),url('https://images.unsplash.com/photo-1524504388940-b1c1722653e1?auto=format&fit=crop&w=1800&q=85') center 38%/cover;border-radius:3px;margin:.4rem 0 2.3rem;display:flex;align-items:center;padding:3.4rem 4rem;color:#fff}
.hero *{color:#fff!important}.hero-copy{max-width:590px}.hero h1{color:#fff!important;margin:.3rem 0 1rem!important}.hero p{color:#F2E9E2!important;font-size:1rem;max-width:480px;line-height:1.7}
.hero-label{font-size:.68rem;letter-spacing:.24em;text-transform:uppercase;color:#E8C9C4!important}
.hero-side{position:absolute;right:3.5%;top:16%;display:flex;flex-direction:column;gap:1.5rem;text-align:right}
.hero-stat strong{display:block;font-family:'Playfair Display',serif;font-size:2rem;font-weight:400}.hero-stat span{font-size:.68rem;letter-spacing:.1em;text-transform:uppercase;color:#F1E6DF!important}
.section-head{display:flex;align-items:end;justify-content:space-between;margin:2.3rem 0 1rem;border-bottom:1px solid var(--line);padding-bottom:.8rem}
.section-head .eyebrow{font-size:.67rem;letter-spacing:.2em;text-transform:uppercase;color:var(--wine);font-weight:700}
.section-head .serif{font-family:'Playfair Display',serif;font-size:2.25rem;color:var(--ink);line-height:1.1}
.editorial-card{background:var(--paper);border:1px solid var(--line);padding:1.2rem;min-height:185px}
.editorial-card .number{font-family:'Playfair Display',serif;font-size:2.2rem;color:var(--wine)}
.editorial-card .card-title{font-family:'Playfair Display',serif;font-size:1.35rem;margin:.4rem 0;color:var(--ink)}
.editorial-card .card-copy{font-size:.86rem;color:var(--muted);line-height:1.6}
.quote{font-family:'Playfair Display',serif;font-size:1.55rem;line-height:1.45;color:var(--wine)}
.footerline{text-align:center;border-top:1px solid var(--line);padding:1.4rem 0 .3rem;margin-top:3rem;color:var(--muted);font-size:.68rem;letter-spacing:.12em;text-transform:uppercase}
@media(max-width:850px){.block-container{padding:1rem 1rem 2rem}.hero{padding:2rem;min-height:380px}.hero-side{display:none}.section-head .serif{font-size:1.8rem}.brandnote{display:none}}
</style>
""", unsafe_allow_html=True)

# Navigation and brand header
st.markdown("<div class='brandline'><div class='brandmark'>HAIR JOURNEY <span style='font-size:1rem'>✳</span></div><div class='brandnote'>A personal hair-care journal · Independent student prototype</div></div>", unsafe_allow_html=True)
page = st.radio("Navigate", ["Home", "Daily Routine", "Progress Journal", "My History", "Product Guidance", "About"], horizontal=True, label_visibility="collapsed")

# Helper components
def section_title(eyebrow, title, caption=None):
    st.markdown(f"<div class='section-head'><div><div class='eyebrow'>{eyebrow}</div><div class='serif'>{title}</div></div></div>", unsafe_allow_html=True)
    if caption:
        st.caption(caption)

def header(title, subtitle, kicker="YOUR PERSONAL WELLNESS SPACE"):
    st.markdown(f"<div class='kicker'>{kicker}</div>", unsafe_allow_html=True)
    st.title(title)
    st.write(subtitle)
    st.divider()

def routine_frame(df):
    return df[df["entry_type"] == "Routine"].copy() if not df.empty else df.copy()

# HOME / DASHBOARD
if page == "Home":
    df = load_entries()
    routines = routine_frame(df)
    total = len(routines)
    completed = int((routines["status"] == "Completed").sum()) if total else 0
    partial = int((routines["status"] == "Partially completed").sum()) if total else 0
    journal_count = int((df["entry_type"] == "Progress").sum()) if not df.empty else 0
    consistency = completed / total * 100 if total else 0

    st.markdown(f"""
    <div class='hero'>
      <div class='hero-copy'>
        <div class='hero-label'>A NEW WAY TO CARE FOR YOURSELF</div>
        <h1>Your hair journey,<br>at your own pace.</h1>
        <p>A thoughtful space to build a routine, record what you notice and make every check-in count. Your journey is personal — your progress should be too.</p>
      </div>
      <div class='hero-side'>
        <div class='hero-stat'><strong>{total}</strong><span>Routine check-ins</span></div>
        <div class='hero-stat'><strong>{journal_count}</strong><span>Journal entries</span></div>
        <div class='hero-stat'><strong>{consistency:.0f}%</strong><span>Routine completion</span></div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    section_title("YOUR PERSONAL OVERVIEW", "A little progress, thoughtfully recorded", "These numbers reflect only the entries you choose to save.")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Routine entries", total)
    m2.metric("Completed", completed)
    m3.metric("Partially done", partial)
    m4.metric("Journal check-ins", journal_count)

    section_title("THE HAIR JOURNEY", "Make space for your routine")
    c1, c2, c3 = st.columns(3, gap="large")
    with c1:
        st.markdown("<div class='editorial-card'><div class='number'>01</div><div class='card-title'>Daily ritual</div><div class='card-copy'>Record the routine you followed today. Small, honest check-ins are more useful than perfect streaks.</div></div>", unsafe_allow_html=True)
    with c2:
        st.markdown("<div class='editorial-card'><div class='number'>02</div><div class='card-title'>Progress journal</div><div class='card-copy'>Capture observations and optional photos in one place, so you can look back over time.</div></div>", unsafe_allow_html=True)
    with c3:
        st.markdown("<div class='editorial-card'><div class='number'>03</div><div class='card-title'>Your history</div><div class='card-copy'>Revisit the notes and check-ins you have saved whenever you need a clearer picture.</div></div>", unsafe_allow_html=True)

    section_title("A WEEK IN REVIEW", "Your recent rhythm")
    days = [date.today() - timedelta(days=i) for i in reversed(range(7))]
    weekly = []
    for day in days:
        day_rows = routines[routines["entry_date"] == day.isoformat()] if total else pd.DataFrame()
        status = day_rows.iloc[0]["status"] if not day_rows.empty else "Not recorded"
        weekly.append({"Day": day.strftime("%a %d"), "Status": status})
    w1, w2 = st.columns([1.2, 1], gap="large")
    with w1:
        with st.container(border=True):
            for item in weekly:
                a, b = st.columns([1, 2])
                a.write(f"**{item['Day']}**")
                b.write(item["Status"])
    with w2:
        with st.container(border=True):
            st.markdown("<div class='kicker'>A GENTLE NOTE</div><div class='quote'>Consistency is a practice, not a perfection test.</div>", unsafe_allow_html=True)
            st.write("This journal helps organise your routine and observations. It does not measure medical outcomes or guarantee hair growth.")

    section_title("FROM YOUR JOURNAL", "Recently saved")
    if df.empty:
        callout("Your journal is ready when you are. Add your first routine entry or check-in to begin.")
    else:
        for _, row in df.head(3).iterrows():
            with st.container(border=True):
                st.markdown(f"**{row['entry_date']}  ·  {row['entry_type']}**")
                if row["status"]: st.caption(row["status"])
                if row["notes"]: st.write(row["notes"])

# DAILY ROUTINE
elif page == "Daily Routine":
    header("Daily Routine", "A calm daily check-in. Record what you actually did — no pressure, no judgement.", "THE DAILY RITUAL")
    st.markdown("<div class='quote'>A routine becomes meaningful when it fits into real life.</div>", unsafe_allow_html=True)
    st.write("")
    with st.form("routine_form", clear_on_submit=True):
        selected_date = st.date_input("Check-in date", value=date.today(), max_value=date.today())
        st.markdown("**How did your routine go?**")
        status = st.radio("Routine status", ["Completed", "Partially completed", "Not completed"], horizontal=True, label_visibility="collapsed")
        notes = st.text_area("Your notes (optional)", placeholder="What did you use? What did you skip? Did you notice anything you want to remember?")
        submitted = st.form_submit_button("Save today's check-in", use_container_width=True)
        if submitted:
            with get_connection() as conn:
                existing = conn.execute("SELECT id FROM entries WHERE entry_date=? AND entry_type='Routine'", (selected_date.isoformat(),)).fetchone()
            if existing:
                callout("A routine entry already exists for this date. You can review it in My History.", "warning")
            else:
                save_entry(selected_date, "Routine", status, notes)
                callout("Your routine check-in has been saved.", "success")
                st.rerun()

# PROGRESS JOURNAL
elif page == "Progress Journal":
    header("Progress Journal", "Keep personal notes and optional photos together, in your own words.", "THE PERSONAL JOURNAL")
    callout("Your photos and notes are stored in this app's project folder. Only upload photos you are comfortable storing.")
    with st.form("journal_form", clear_on_submit=True):
        journal_date = st.date_input("Check-in date", value=date.today(), max_value=date.today())
        feeling = st.select_slider("How do you feel about your routine right now?", options=["Frustrated", "Unsure", "Neutral", "Positive", "Confident"], value="Neutral")
        observation = st.text_area("Your observations", placeholder="Write about your routine, scalp comfort, questions or anything you want to remember.")
        photo = st.file_uploader("Add a progress photo (optional)", type=["jpg", "jpeg", "png"])
        submitted = st.form_submit_button("Save journal entry", use_container_width=True)
        if submitted:
            photo_path = save_uploaded_photo(photo)
            save_entry(journal_date, "Progress", feeling, observation, photo_path)
            callout("Your journal entry has been saved.", "success")
            st.rerun()

# HISTORY
elif page == "My History":
    header("My History", "A personal record of the routines and reflections you have saved.", "YOUR RECORD")
    df = load_entries()
    if df.empty:
        callout("No entries yet. Your saved activity will appear here.")
    else:
        f1, f2 = st.columns(2)
        with f1: kind = st.selectbox("Entry type", ["All entries", "Routine", "Progress"])
        with f2: search = st.text_input("Search your notes", placeholder="Type a word or phrase...")
        filtered = df.copy()
        if kind != "All entries": filtered = filtered[filtered["entry_type"] == kind]
        if search.strip(): filtered = filtered[filtered["notes"].fillna("").str.contains(search.strip(), case=False, na=False)]
        st.caption(f"Showing {len(filtered)} of {len(df)} saved entries")
        if filtered.empty: callout("No entries match your filters.", "warning")
        for _, row in filtered.iterrows():
            with st.expander(f"{row['entry_date']}  ·  {row['entry_type']}"):
                if row["status"]: st.markdown(f"**Status / feeling:** {row['status']}")
                if row["notes"]: st.write(row["notes"])
                if row["photo_path"]:
                    photo_path = Path(row["photo_path"])
                    if photo_path.exists(): st.image(str(photo_path), caption="Saved journal photo", width=420)
                    else: st.caption("The photo file is not available in this environment.")

# PRODUCT GUIDANCE
elif page == "Product Guidance":
    header("Product Guidance", "Helpful prompts for organising your hair-care questions and routine.", "LEARN & UNDERSTAND")
    callout("General information only. Follow the product label and consult a qualified healthcare professional for personal medical advice.", "warning")
    guidance = [
        ("How can I maintain a regular routine?", "Choose a time that fits your day. Follow the product label and use a reminder if it helps you remember."),
        ("When should I expect results?", "Timelines vary by person and product. Check the manufacturer's official product information. Advertised timelines are not a guarantee."),
        ("Can I combine different hair-care products?", "Check each label carefully. If you are unsure about combining supplements or treatments, ask a qualified healthcare professional or pharmacist."),
        ("What if I notice an unwanted reaction?", "Stop using the suspected product and seek advice from a qualified healthcare professional. Get urgent medical help if the reaction is severe."),
        ("Why keep a progress journal?", "Personal notes can help you remember your routine, track how you feel and prepare clear questions for a healthcare professional."),
        ("Does Hair Journey diagnose hair loss?", "No. Hair Journey is a personal organisation tool. It does not diagnose conditions, recommend treatment or guarantee hair growth."),
    ]
    for question, answer in guidance:
        with st.expander(question): st.write(answer)

# ABOUT
elif page == "About":
    header("A more considered care experience.", "Hair Journey is a customer-focused wellness technology concept built around routine clarity, personal observations and progress reflection.", "THE IDEA")
    st.markdown("<div class='quote'>The best experience is not just about the product. It is also about the guidance, confidence and support around it.</div>", unsafe_allow_html=True)
    st.write("")
    a, b = st.columns(2, gap="large")
    with a:
        st.markdown("### What it offers")
        st.write("Daily routine check-ins, a personal progress journal, optional photo records, searchable history and general product-use prompts.")
        st.markdown("### Why it exists")
        st.write("The concept explores how simple digital tools may help customers feel more organised and informed during a personal hair-care journey.")
    with b:
        st.markdown("### Built with")
        st.write("Python · Streamlit · SQLite · Pandas")
        st.markdown("### Important note")
        st.write("Hair Journey is an independent student prototype for a fellowship challenge. It is not an official Man Matters product, service or endorsement, and it does not provide medical advice.")

st.markdown("<div class='footerline'>HAIR JOURNEY · YOUR ROUTINE, YOUR RECORD · INDEPENDENT STUDENT PROTOTYPE</div>", unsafe_allow_html=True)
