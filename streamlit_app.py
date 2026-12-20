import random
import streamlit as st
from html import escape

# ==========================================================
# MAGJIA E FESTAVE 2026
# Kartolinë digjitale festive nga nxënësit e klasës VIII-A
# ==========================================================

st.set_page_config(
    page_title="Magjia e Festave 2026",
    page_icon="❄️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------- STILI VIZUAL ----------------------

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Montserrat:wght@300;400;500;600;700&display=swap');

    :root {
        --blu: #09182d;
        --blu2: #102844;
        --akull: #dcecff;
        --argjend: #c7d8e9;
        --arte: #d8bd83;
    }

    .stApp {
        background:
            radial-gradient(circle at 50% 0%, rgba(54, 104, 151, .30), transparent 38%),
            linear-gradient(145deg, #071426 0%, #102943 52%, #071426 100%);
        color: #f4f7fb;
        font-family: 'Montserrat', sans-serif;
    }

    [data-testid="stHeader"] { background: rgba(0,0,0,0); }
    [data-testid="stToolbar"] { right: 1rem; }
    [data-testid="stMainBlockContainer"] { padding-top: 2rem; padding-bottom: 3rem; max-width: 1100px; }

    h1, h2, h3 {
        font-family: 'Cormorant Garamond', serif !important;
        color: #f5f8ff !important;
    }

    p, label, .stMarkdown { color: #e4edf8; }

    .eyebrow {
        color: #d8bd83;
        letter-spacing: .28em;
        text-transform: uppercase;
        font-size: .72rem;
        font-weight: 600;
        text-align: center;
    }

    .hero-title {
        font-family: 'Cormorant Garamond', serif;
        font-size: clamp(2.6rem, 7vw, 5.2rem);
        line-height: 1.0;
        font-weight: 600;
        text-align: center;
        color: #f8fbff;
        text-shadow: 0 0 28px rgba(193, 221, 255, .22);
        margin: .45rem 0 .6rem 0;
    }

    .hero-subtitle {
        text-align: center;
        color: #c9d9ec;
        font-family: 'Cormorant Garamond', serif;
        font-size: clamp(1.15rem, 2.5vw, 1.65rem);
        letter-spacing: .04em;
    }

    .glass-card {
        background: linear-gradient(145deg, rgba(255,255,255,.10), rgba(255,255,255,.035));
        border: 1px solid rgba(220,236,255,.22);
        border-radius: 22px;
        padding: 1.5rem;
        box-shadow: 0 18px 55px rgba(0,0,0,.20);
        backdrop-filter: blur(8px);
    }

    .gold-line {
        height: 1px;
        width: 110px;
        margin: 1.2rem auto;
        background: linear-gradient(90deg, transparent, #d8bd83, transparent);
    }

    .author {
        color: #e5d2a7;
        font-weight: 700;
        letter-spacing: .12em;
        text-align: center;
        font-size: clamp(1rem, 2.4vw, 1.35rem);
    }

    .small-note {
        color: #c3d3e6;
        text-align: center;
        font-size: .88rem;
        line-height: 1.7;
    }

    .wish-star {
        display: inline-block;
        color: #f1d99e;
        font-size: 1.35rem;
        margin: .2rem .5rem;
        text-shadow: 0 0 15px rgba(241,217,158,.65);
    }

    div.stButton > button {
        border: 1px solid rgba(221,237,255,.45);
        border-radius: 999px;
        color: #f7fbff;
        background: linear-gradient(100deg, #24496d, #38648b);
        padding: .65rem 1.35rem;
        font-weight: 600;
        transition: all .25s ease;
    }
    div.stButton > button:hover {
        border-color: #e5d2a7;
        color: #fff;
        background: linear-gradient(100deg, #315d85, #497ba5);
        transform: translateY(-2px);
    }

    div[data-baseweb="input"] input,
    div[data-baseweb="textarea"] textarea {
        background: rgba(255,255,255,.08);
        color: white;
        border-color: rgba(220,236,255,.3);
    }

    .stTextInput label, .stTextArea label { color: #e4edf8 !important; }

    .footer {
        color: #b8cbe0;
        text-align: center;
        font-size: .82rem;
        letter-spacing: .04em;
        padding-top: 1.2rem;
    }

    @media (max-width: 640px) {
        [data-testid="stMainBlockContainer"] { padding-left: 1rem; padding-right: 1rem; }
        .glass-card { padding: 1.1rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Animacioni i borës (HTML/CSS i pavarur)
st.markdown(
    """
    <style>
      .snow-layer {
        position: fixed; inset: 0; pointer-events: none; overflow: hidden;
        z-index: 999; opacity: .72;
      }
      .flake {
        position: absolute; top: -12vh; color: #fff; user-select: none;
        text-shadow: 0 0 8px rgba(220,240,255,.8);
        animation-name: snowfall; animation-timing-function: linear;
        animation-iteration-count: infinite;
      }
      @keyframes snowfall {
        0% { transform: translate3d(0,-10vh,0) rotate(0deg); }
        100% { transform: translate3d(45px,115vh,0) rotate(300deg); }
      }
    </style>
    <div class="snow-layer">
      <span class="flake" style="left:4%;font-size:13px;animation-duration:13s;animation-delay:-4s">❄</span>
      <span class="flake" style="left:13%;font-size:19px;animation-duration:17s;animation-delay:-9s">✦</span>
      <span class="flake" style="left:22%;font-size:11px;animation-duration:12s;animation-delay:-2s">❄</span>
      <span class="flake" style="left:31%;font-size:16px;animation-duration:19s;animation-delay:-12s">❅</span>
      <span class="flake" style="left:43%;font-size:12px;animation-duration:14s;animation-delay:-7s">✧</span>
      <span class="flake" style="left:54%;font-size:20px;animation-duration:18s;animation-delay:-5s">❄</span>
      <span class="flake" style="left:65%;font-size:12px;animation-duration:15s;animation-delay:-11s">✦</span>
      <span class="flake" style="left:76%;font-size:17px;animation-duration:20s;animation-delay:-3s">❅</span>
      <span class="flake" style="left:87%;font-size:13px;animation-duration:14s;animation-delay:-8s">❄</span>
      <span class="flake" style="left:96%;font-size:18px;animation-duration:17s;animation-delay:-13s">✧</span>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------- TË DHËNAT ----------------------

if "desires" not in st.session_state:
    st.session_state.desires = []

if "personal_message" not in st.session_state:
    st.session_state.personal_message = ""

if "surprise" not in st.session_state:
    st.session_state.surprise = ""

urime_surprize = [
    "Le të sjellë viti i ri shëndet, paqe dhe ditë plot gëzim!",
    "Uroj që çdo ëndërr e bukur të gjejë rrugën drejt realizimit!",
    "Qoftë çdo ditë e vitit të ri një mundësi për të buzëqeshur!",
    "Le të mos mungojnë dashuria, mirësia dhe shpresa në familjen tuaj!",
    "Një vit i ri plot dritë, frymëzim dhe kujtime të bukura!",
    "Gëzimi i festave ju shoqëroftë gjatë gjithë vitit!"
]

# ---------------------- KRYEFAQJA ----------------------

st.markdown('<div class="eyebrow">Një përshëndetje festive nga komuniteti ynë</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-title">MAGJIA E FESTAVE 2026</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-subtitle">Një kartolinë digjitale festive</div>', unsafe_allow_html=True)
st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

st.markdown(
    """
    <div class="glass-card" style="text-align:center;">
      <div style="font-size:4.6rem;line-height:1.25;filter:drop-shadow(0 0 18px rgba(194,222,255,.35));">
        ❄️ 🎄 ✨
      </div>
      <div style="font-family:'Cormorant Garamond',serif;font-size:1.8rem;color:#f5e6c4;margin:.4rem 0;">
        Gëzuar Festat e Fundvitit!
      </div>
      <div style="max-width:720px;margin:0 auto;color:#e4edf8;line-height:1.9;font-size:1rem;">
        Le të jetë kjo periudhë një kohë gëzimi, mirënjohjeje dhe shprese.
        Qoftë viti i ri i mbushur me shëndet, dashuri, suksese dhe ëndrra të realizuara.
        Urojmë që drita e festave të sjellë ngrohtësi në çdo familje dhe buzëqeshje në çdo zemër.
      </div>
      <div class="gold-line"></div>
      <div style="color:#dcecff;font-size:.9rem;letter-spacing:.08em;">ME URIMET MË TË MIRA</div>
      <div class="author" style="margin-top:.55rem;">NXËNËSIT E KLASËS VIII-A</div>
      <div class="small-note" style="margin-top:.65rem;">Një dhuratë digjitale për komunitetin tonë arsimor.</div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.write("")
st.markdown(
    '<p class="small-note">Zgjidhni një nga hapësirat festive më poshtë dhe bëhuni pjesë e magjisë.</p>',
    unsafe_allow_html=True,
)

seksioni = st.radio(
    "Eksploro kartolinën",
    ["Kartolina festive", "Pema e dëshirave", "Urimi im për ty", "Kutia surprizë"],
    horizontal=True,
    label_visibility="collapsed",
)

st.write("")

# ---------------------- 1. KARTOLINA FESTIVE ----------------------

if seksioni == "Kartolina festive":
    st.markdown('<div class="eyebrow">Një mesazh për të gjithë</div>', unsafe_allow_html=True)
    st.markdown("<h2 style='text-align:center;'>Le të ndajmë dritën e festave</h2>", unsafe_allow_html=True)
    st.markdown(
        """
        <div class="glass-card">
          <p style="font-family:'Cormorant Garamond',serif;font-size:1.45rem;text-align:center;color:#f5e6c4;">
            Festat janë më të bukura kur magjia ndahet me të gjithë!
          </p>
          <p style="text-align:center;line-height:2;">
            Në këtë fundvit, le të lëmë pas gjithçka që na rëndon dhe të mirëpresim
            ditë të reja me zemër të hapur. Le të kemi më shumë mirësi, më shumë
            buzëqeshje dhe më shumë arsye për të qenë pranë njëri-tjetrit.
          </p>
          <p style="text-align:center;line-height:2;">
            Gëzuar Krishtlindjet dhe Vitin e Ri! Paçi shëndet, mbarësi dhe lumturi!
          </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------------------- 2. PEMA E DËSHIRAVE ----------------------

elif seksioni == "Pema e dëshirave":
    st.markdown('<div class="eyebrow">Çdo dëshirë është një yll</div>', unsafe_allow_html=True)
    st.markdown("<h2 style='text-align:center;'>Pema e dëshirave</h2>", unsafe_allow_html=True)
    st.markdown(
        '<p class="small-note">Shkruaj një dëshirë të bukur për vitin e ri. Ajo do t’i bashkohet pemës sonë festive.</p>',
        unsafe_allow_html=True,
    )

    with st.form("wish_form", clear_on_submit=True):
        emri = st.text_input("Emri (opsional)", max_chars=40, placeholder="Shkruaj emrin tënd")
        deshira = st.text_area("Dëshira jote", max_chars=180, placeholder="Për vitin e ri dëshiroj...")
        dergo = st.form_submit_button("✨ Shto dëshirën në pemë")

        if dergo:
            if deshira.strip():
                st.session_state.desires.append({
                    "name": emri.strip() or "Një mik i festave",
                    "wish": deshira.strip()
                })
                st.success("Dëshira jote u vendos në pemën festive!")
            else:
                st.warning("Shkruaj një dëshirë përpara se ta dërgosh.")

    st.markdown(
        """
        <div style="text-align:center;font-size:4.8rem;line-height:1.3;
                    filter:drop-shadow(0 0 20px rgba(226,204,145,.3));">
          ⭐<br>🎄<br>✨
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.session_state.desires:
        st.markdown("### Dëshirat që ndriçojnë pemën tonë")
        for item in reversed(st.session_state.desires):
            st.markdown(
                f"""
                <div class="glass-card" style="margin-bottom:.7rem;padding:1rem;">
                  <span class="wish-star">✦</span>
                  <strong>{escape(item['wish'])}</strong>
                  <div style="text-align:right;color:#c4d5e8;font-size:.8rem;margin-top:.4rem;">
                    — {escape(item['name'])}
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
    else:
        st.info("Pema pret dëshirën tënde të parë. Bëhu ti ylli i parë!")

# ---------------------- 3. URIMI IM PËR TY ----------------------

elif seksioni == "Urimi im për ty":
    st.markdown('<div class="eyebrow">Një urim i veçantë</div>', unsafe_allow_html=True)
    st.markdown("<h2 style='text-align:center;'>Krijo urimin tënd personal</h2>", unsafe_allow_html=True)
    st.markdown(
        '<p class="small-note">Shkruaj emrin dhe për kë dëshiron të jetë urimi. Kartolina do të krijojë një përshëndetje të personalizuar.</p>',
        unsafe_allow_html=True,
    )

    with st.form("personal_form"):
        personi = st.text_input("Emri yt", max_chars=40, placeholder="P.sh. Ana")
        marresi = st.text_input("Për kë është urimi?", max_chars=50, placeholder="P.sh. familjen time")
        krijo = st.form_submit_button("💌 Krijo urimin")

        if krijo:
            if personi.strip() and marresi.strip():
                st.session_state.personal_message = (
                    f"Me shumë dashuri, {personi.strip()}, "
                    f"të përcjell urimet më të ngrohta për {marresi.strip()}. "
                    "Qoftë viti i ri i mbushur me shëndet, paqe, gëzim dhe plot momente të bukura!"
                )
            else:
                st.session_state.personal_message = ""
                st.warning("Plotëso të dyja fushat për të krijuar urimin.")

    if st.session_state.personal_message:
        st.markdown(
            f"""
            <div class="glass-card" style="margin-top:1rem;text-align:center;">
              <div style="font-size:2.5rem;">💌 ✨</div>
              <h3 style="color:#f2dfb5 !important;">Një urim vetëm për ty</h3>
              <p style="font-size:1.08rem;line-height:2;">{escape(st.session_state.personal_message)}</p>
              <div class="gold-line"></div>
              <div class="author">GËZUAR FESTAT!</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ---------------------- 4. KUTIA SURPRIZË ----------------------

elif seksioni == "Kutia surprizë":
    st.markdown('<div class="eyebrow">Një surprizë po të pret</div>', unsafe_allow_html=True)
    st.markdown("<h2 style='text-align:center;'>Kutia magjike e urimeve</h2>", unsafe_allow_html=True)
    st.markdown(
        '<p class="small-note">Kliko butonin dhe zbulo një mesazh të bukur për festat.</p>',
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns([1, 1.3, 1])
    with col2:
        st.markdown(
            "<div style='text-align:center;font-size:7rem;filter:drop-shadow(0 0 22px rgba(226,204,145,.35));'>🎁</div>",
            unsafe_allow_html=True,
        )
        if st.button("✨ Zbulo surprizën", width="stretch"):
            st.session_state.surprise = random.choice([u for u in urime_surprize if u != st.session_state.surprise])

    if st.session_state.surprise:
        st.markdown(
            f"""
            <div class="glass-card" style="text-align:center;margin-top:1.2rem;">
              <div style="font-size:2rem;">🌟</div>
              <p style="font-family:'Cormorant Garamond',serif;font-size:1.65rem;color:#f5e6c4;line-height:1.5;">
                {st.session_state.surprise}
              </p>
              <div class="author">GËZUAR FESTAT!</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ---------------------- FUNDI I FAQES ----------------------

st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="footer">
      Me dashuri dhe urimet më të mira,<br>
      <strong style="color:#e5d2a7;letter-spacing:.1em;">NXËNËSIT E KLASËS VIII-A</strong><br>
      <span style="font-size:.75rem;">MAGJIA E FESTAVE 2026 · KARTOLINË DIGJITALE</span>
    </div>
    """,
    unsafe_allow_html=True,
)
