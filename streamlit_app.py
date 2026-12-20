# -*- coding: utf-8 -*-
"""Magjia e Festave 2026 – Klasa VIII-A
Instalimi: python -m pip install "streamlit>=1.49,<2"
Nisja: python -m streamlit run magjia_e_festave_2026_personalizuar.py
"""
import math
import os
import random
import sqlite3
import unicodedata
from contextlib import closing
from html import escape
from pathlib import Path

import streamlit as st


# ================================================================
# 1. SHKRUAJ KËTU EMRAT DHE URIMET E PERSONALIZUARA
# ================================================================
# Shto një rresht për çdo person, sipas shembullit.
# Emri mund të shkruhet me shkronja të mëdha ose të vogla.
# Mund të përdorësh {emri} brenda urimit: zëvendësohet automatikisht.
# Emrat e personave duhen shkruar njësoj siç do të shkruhen në faqe.
URIME_PERSONALE = {
    # "Emër Mbiemër": "Faleminderit, {emri}, për gjithë frymëzimin. Gëzuar festat!",
    # "Një emër tjetër": "Uroj që ky vit të të sjellë plot gëzim dhe suksese!",
}


# ================================================================
# 2. URIMET E RASTËSISHME PËR TË GJITHË VIZITORËT E TJERË
# ================================================================
URIME_RANDOM = [
    "Le të sjellë viti i ri shëndet, paqe dhe ditë plot gëzim!",
    "Uroj që çdo ëndërr e bukur të gjejë rrugën drejt realizimit!",
    "Qoftë çdo ditë e vitit të ri një mundësi për të buzëqeshur!",
    "Le të mos mungojnë dashuria, mirësia dhe shpresa në familjen tënde!",
    "Një vit i ri plot dritë, frymëzim dhe kujtime të bukura!",
    "Gëzimi i festave të shoqëroftë gjatë gjithë vitit!",
    "Uroj që çdo hap i yti të të çojë drejt një ëndrre të re!",
    "Mbush çdo ditë me buzëqeshje, dashuri dhe çaste të paharrueshme!",
    "Le të jetë ky vit fillimi i gjërave më të bukura për ty!",
    "Të uroj një vit të mbushur me miqësi, mirësi dhe suksese!",
    "Mos harro: edhe një buzëqeshje e vogël mund të ndezë dritë të madhe!",
    "Qoftë viti i ri një faqe e bardhë me histori të mrekullueshme!",
]


# ================================================================
# 3. FUNKSIONET – nuk ka nevojë t'i ndryshosh për të shtuar urime
# ================================================================
DB_PATH = Path(os.environ.get("WISHES_DB_PATH") or Path(__file__).with_name("deshirat_festive.sqlite3"))


def normalize_name(name):
    """Prano variante me shkronja të mëdha/vogla, hapësira, ë/ç."""
    name = unicodedata.normalize("NFKD", " ".join(name.split()).casefold())
    return "".join(ch for ch in name if not unicodedata.combining(ch))


def find_greeting(name, previous=""):
    key = normalize_name(name)
    for person, message in URIME_PERSONALE.items():
        if normalize_name(person) == key:
            return message.replace("{emri}", name)
    choices = [wish for wish in URIME_RANDOM if wish != previous]
    return random.choice(choices or URIME_RANDOM) if URIME_RANDOM else "Gëzuar festat!"


def db_connect(path=DB_PATH):
    return sqlite3.connect(path, timeout=15)


def init_db(path=DB_PATH):
    path.parent.mkdir(parents=True, exist_ok=True)
    with closing(db_connect(path)) as conn, conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS wishes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                wish TEXT NOT NULL
            )
        """)


def add_wish(name, wish, path=DB_PATH):
    name = " ".join(name.split())[:40]
    wish = wish.strip()[:180]
    if not name or not wish:
        raise ValueError("Shkruaj emrin dhe dëshirën.")
    with closing(db_connect(path)) as conn, conn:
        conn.execute("INSERT INTO wishes (name, wish) VALUES (?, ?)", (name, wish))


def read_wishes(path=DB_PATH):
    with closing(db_connect(path)) as conn:
        return conn.execute("SELECT id, name, wish FROM wishes ORDER BY id").fetchall()


def tree_html(wishes):
    """Çdo rresht i ruajtur në bazë ka saktësisht një yll me emër."""
    # 5 kate në fillim; me shtimin e dëshirave pema rritet vetvetiu.
    rows = max(5, math.ceil((math.sqrt(8 * len(wishes) + 1) - 1) / 2))
    output = [
        '<div class="tree-scroll">',
        f'<div class="tree-stage" style="--rows:{rows}">',
        '<div class="tree-crown">',
    ]
    index = 0
    for row in range(1, rows + 1):
        output.append('<div class="tree-row">')
        for _ in range(row):
            if index < len(wishes):
                wish_id, name, wish = wishes[index]
                safe_name = escape(name, quote=True)
                tooltip = escape(f"{name}: {wish}", quote=True)
                output.append(
                    f'<div class="tree-slot"><div class="wish-ornament" title="{tooltip}" '
                    f'aria-label="{tooltip}" data-wish-id="{wish_id}">'
                    f'<span class="star-symbol" aria-hidden="true">★</span>'
                    f'<span class="star-name">{safe_name}</span></div></div>'
                )
            else:
                output.append('<div class="tree-slot tree-empty" aria-hidden="true"></div>')
            index += 1
        output.append('</div>')
    output.extend(['</div>', '<div class="tree-trunk"></div>', '</div>', '</div>'])
    return "".join(output)


# ================================================================
# 4. PAMJA FESTIVE
# ================================================================
st.set_page_config(page_title="Magjia e Festave 2026", page_icon="🎁", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Montserrat:wght@400;500;600;700&display=swap');
.stApp {
    background: radial-gradient(ellipse at 50% 0%, #294a75 0%, #101f39 42%, #071322 85%);
    color: #f1f5fa;
}
.stApp [data-testid="stHeader"] { background: transparent; }
.stApp [data-testid="stMainBlockContainer"] { max-width: 780px; padding-top: 2.1rem; }
.stApp h1, .stApp h2, .stApp h3 { color: #f5e6c4; }
.stApp p, .stApp label, .stApp [data-testid="stWidgetLabel"] p { color: #e6f0ff; }
.stApp .stTextInput input, .stApp .stTextArea textarea {
    background: #f4f7fc; color: #12243b; border-radius: 10px;
}
.stApp [data-testid="stForm"] { border: 1px solid #a9c4df40; border-radius: 18px; padding: 1.1rem; }
.stApp .stButton button, .stApp .stFormSubmitButton button {
    background: linear-gradient(135deg, #f8e4ac, #cba45d); color: #17283c;
    font-weight: 700; border: 0; border-radius: 12px; min-height: 46px; width: 100%;
}
.stApp .stButton button p, .stApp .stFormSubmitButton button p { color: #17283c; }
.stApp .stButton button:hover, .stApp .stFormSubmitButton button:hover {
    background: #ffe8ad; color: #17283c;
}
.hero-title { font-family: 'Cormorant Garamond', Georgia, serif; color: #f5e6c4;
    font-size: clamp(2.1rem, 7vw, 3.3rem); line-height: 1.08; text-align: center; font-weight: 700; }
.hero-subtitle { text-align: center; font-size: .95rem; color: #d6e5f7; padding: .6rem 0 .8rem; }
.gift { text-align:center; font-size: 5.4rem; line-height:1.15; padding: .25rem 0 0;
    filter:drop-shadow(0 0 20px #f6d58c66); animation: float-gift 3s ease-in-out infinite; }
@keyframes float-gift { 50% { transform: translateY(-5px); }}
.section-title { font-family: 'Cormorant Garamond', Georgia, serif; font-size: 2rem;
    color: #f5e6c4; font-weight: 700; text-align: center; margin: .3rem 0; }
.small-note { text-align:center; color: #d6e5f7; font-size: .93rem; margin-bottom: .85rem; }
.gold-line { height: 1px; margin: 1.6rem auto; width: 78%;
    background: linear-gradient(90deg, transparent,#d7b97b,transparent); }
.glass-card { border: 1px solid #dfc48c80; border-radius: 18px; padding: 1.4rem;
    text-align:center; margin: .6rem 0 1rem; background: linear-gradient(150deg,#294268bb,#102540dd);
    box-shadow: 0 8px 32px #0003; overflow-wrap: anywhere; }
.greeting-name { font-family: 'Cormorant Garamond', Georgia, serif; font-size: 2rem;
    color: #ffe4a5; font-weight: 700; margin: .2rem 0 .6rem; }
.greeting-msg { font-family: 'Cormorant Garamond', Georgia, serif; font-size: 1.6rem;
    line-height: 1.45; color: #f9f1df; }
.author { color: #e7cb90; letter-spacing: .08em; font-size: .78rem;
    font-weight: 700; margin-top: 1rem; }
.tree-scroll { max-width:100%; overflow-x:auto; padding: .25rem .25rem .8rem; }
.tree-stage { --slot: 66px; position:relative; width: max(100%, calc(var(--rows) * var(--slot) + 20px));
    display:flex; flex-direction:column; align-items:center; padding: 8px 0 0; }
.tree-crown { position:relative; isolation:isolate; display:flex; flex-direction:column; align-items:center;
    width: calc(var(--rows) * var(--slot) + 20px); padding: 7px 0 9px; }
.tree-crown::before {
    content:""; position:absolute; z-index:-1; inset:0;
    background: linear-gradient(90deg,#0a473c,#176a4d 49%,#0c4538);
    clip-path: polygon(50% 0%, 63% 20%, 59% 20%, 76% 44%, 70% 44%, 88% 70%, 82% 70%,
      100% 100%, 0% 100%, 18% 70%, 12% 70%, 30% 44%, 24% 44%, 41% 20%, 37% 20%);
}
.tree-row { display:flex; justify-content:center; }
.tree-slot { width:var(--slot); min-height:64px; display:flex; align-items:center; justify-content:center; }
.wish-ornament { display:flex; flex-direction:column; align-items:center; width:100%; padding:0 3px; }
.star-symbol { color:#ffdb77; font-size:30px; line-height:1.05; text-shadow:0 0 13px #ffc85eb3; }
.star-name { color:#fff7df; font-size:10px; line-height:1.15; font-weight:700;
    text-align:center; background:#082a25e6; padding:3px 4px; border-radius:6px;
    max-width:100%; overflow-wrap:anywhere; }
.tree-trunk { width:33px; height:28px; background:linear-gradient(90deg,#70503b,#9a7450,#604331);
    border-radius: 0 0 5px 5px; }
.wish-detail { border-bottom:1px solid #94b3d333; padding:.65rem .1rem; color:#eff5fc; overflow-wrap:anywhere; }
.wish-detail strong { color:#f7d78e; }
.footer { text-align:center; color:#d0dff0; font-size:.88rem; padding:0 0 1rem; }
.snow { position:fixed; inset:0; pointer-events:none; overflow:hidden; z-index:9; }
.flake { position:absolute; top:-30px; color:#e3f3ff; opacity:.55; animation: snowfall linear infinite; }
@keyframes snowfall { from {transform:translateY(-30px);} to {transform:translateY(110vh) translateX(30px);} }
@media(max-width: 480px) {
    .stApp [data-testid="stMainBlockContainer"] { padding-left: 1rem; padding-right:1rem; }
    .tree-stage { --slot: 54px; }
    .star-name { font-size:9px; }
    .glass-card { padding:1rem; }
}
@media(prefers-reduced-motion: reduce) { .flake, .gift { animation:none; } .snow { display:none; } }
</style>
<div class="snow" aria-hidden="true">
  <span class="flake" style="left:5%;font-size:14px;animation-duration:13s;animation-delay:-6s">❄</span>
  <span class="flake" style="left:17%;font-size:19px;animation-duration:17s;animation-delay:-2s">❅</span>
  <span class="flake" style="left:29%;font-size:12px;animation-duration:15s;animation-delay:-10s">✦</span>
  <span class="flake" style="left:41%;font-size:16px;animation-duration:21s;animation-delay:-12s">❄</span>
  <span class="flake" style="left:56%;font-size:20px;animation-duration:18s;animation-delay:-5s">❄</span>
  <span class="flake" style="left:67%;font-size:12px;animation-duration:15s;animation-delay:-11s">✦</span>
  <span class="flake" style="left:78%;font-size:17px;animation-duration:20s;animation-delay:-3s">❅</span>
  <span class="flake" style="left:88%;font-size:13px;animation-duration:14s;animation-delay:-8s">❄</span>
  <span class="flake" style="left:96%;font-size:18px;animation-duration:17s;animation-delay:-13s">✧</span>
</div>
""", unsafe_allow_html=True)

# Kutia surprizë është e para në faqe.
st.markdown('<div class="hero-title">MAGJIA E FESTAVE 2026</div>', unsafe_allow_html=True)
st.markdown('<div class="gift" aria-hidden="true">🎁</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">Kutia magjike e urimeve</div>', unsafe_allow_html=True)
st.markdown('<div class="small-note">Shkruaj emrin tënd dhe zbulo urimin që të pret.</div>', unsafe_allow_html=True)

with st.form("surprise_form", clear_on_submit=False):
    entered_name = st.text_input("Emri dhe mbiemri", placeholder="Shkruaj emrin tënd", max_chars=40)
    reveal = st.form_submit_button("✨ Zbulo surprizën")

if reveal:
    clean_name = " ".join(entered_name.split())
    if clean_name:
        previous = st.session_state.get("greeting", "")
        old_name = st.session_state.get("recipient", "")
        st.session_state["recipient"] = clean_name
        st.session_state["greeting"] = find_greeting(clean_name, previous)
        # Plotëso emrin te pema për të njëjtin vizitor, pa fshirë një emër tjetër të shkruar.
        if not st.session_state.get("tree_name") or st.session_state.get("tree_name") == old_name:
            st.session_state["tree_name"] = clean_name
    else:
        st.session_state.pop("recipient", None)
        st.session_state.pop("greeting", None)
        st.warning("Shkruaj emrin përpara se të hapësh kutinë.")

if st.session_state.get("greeting"):
    name = escape(st.session_state["recipient"], quote=True)
    greeting = escape(st.session_state["greeting"], quote=True)
    st.markdown(
        f'<div class="glass-card"><div style="font-size:2rem">🌟</div>'
        f'<div class="greeting-name">{name}, gëzuar festat!</div>'
        f'<div class="greeting-msg">{greeting}</div>'
        '<div class="author">ME URIMET MË TË MIRA · KLASA VIII-A</div></div>',
        unsafe_allow_html=True,
    )

st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">🎄 Pema e dëshirave</div>', unsafe_allow_html=True)
st.markdown('<div class="small-note">Çdo dëshirë ndez një yll të ri me emrin tënd në pemën tonë të përbashkët.</div>', unsafe_allow_html=True)

try:
    init_db()
    db_ready = True
except (sqlite3.Error, OSError):
    db_ready = False
    st.error("Pema nuk mund të ruajë dëshira për momentin. Kontrollo dosjen e ruajtjes në server.")

# Formulari është jashtë fragmentit që rifreskohet, që të mos ndërpritet shkrimi.
if db_ready:
    if "tree_name" not in st.session_state:
        st.session_state["tree_name"] = st.session_state.get("recipient", "")

    def submit_tree_wish():
        name = st.session_state.get("tree_name", "").strip()
        wish = st.session_state.get("tree_wish", "").strip()
        try:
            add_wish(name, wish)
        except ValueError as exc:
            st.session_state["wish_status"] = ("warning", str(exc))
        except (sqlite3.Error, OSError):
            st.session_state["wish_status"] = ("error", "Dëshira nuk u ruajt. Provo përsëri.")
        else:
            st.session_state["tree_wish"] = ""
            st.session_state["wish_status"] = ("success", "Ylli yt u shtua në pemë! ✨")

    with st.form("wish_form", clear_on_submit=False):
        st.text_input("Emri për yllin", key="tree_name", max_chars=40, placeholder="Shkruaj emrin")
        st.text_area("Dëshira jote për Vitin e Ri", key="tree_wish", max_chars=180,
                     placeholder="Për vitin e ri dëshiroj...")
        st.caption("Emri dhe dëshira do të jenë të dukshme për vizitorët e tjerë.")
        st.form_submit_button("⭐ Shto yllin tim në pemë", on_click=submit_tree_wish)

    if "wish_status" in st.session_state:
        kind, message = st.session_state.pop("wish_status")
        getattr(st, kind)(message)

    @st.fragment(run_every="5s")
    def show_tree():
        try:
            wishes = read_wishes()
        except (sqlite3.Error, OSError):
            st.warning("Pema nuk mund të përditësohet tani. Do të provojë përsëri.")
            return

        count = len(wishes)
        st.markdown(
            f'<div class="small-note"><strong>{count}</strong> {"yll" if count == 1 else "yje"} në pemë</div>'
            + tree_html(wishes), unsafe_allow_html=True,
        )
        if not wishes:
            st.caption("Pema pret yllin e parë!")
        else:
            with st.expander("Lexo dëshirat e pemës"):
                details = []
                for _, name, wish in reversed(wishes):
                    details.append(
                        f'<div class="wish-detail"><strong>★ {escape(name)}</strong> — {escape(wish)}</div>'
                    )
                st.markdown("".join(details), unsafe_allow_html=True)

    show_tree()

st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)
st.markdown(
    '<div class="footer">Me dashuri dhe urimet më të mira,<br>'
    '<strong style="color:#e5d2a7">NXËNËSIT E KLASËS VIII-A</strong><br>'
    'MAGJIA E FESTAVE 2026</div>', unsafe_allow_html=True,
)
