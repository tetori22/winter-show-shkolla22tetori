
import streamlit as st
import random
import html
import requests
import streamlit.components.v1 as components

# ==========================================
# CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Winter Show 2026 ❄️",
    page_icon="❄️",
    layout="centered"
)

# ==========================================
# DATABASE CONNECTION - SUPABASE REST API
# ==========================================

try:
    SUPABASE_URL = st.secrets["SUPABASE_URL"].rstrip("/")
    SUPABASE_KEY = st.secrets["SUPABASE_KEY"]

    HEADERS = {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}",
        "Content-Type": "application/json",
        "Prefer": "return=minimal"
    }

    DATABASE_URL = f"{SUPABASE_URL}/rest/v1/winter_wishes"

    database_connected = True

except Exception:
    database_connected = False
    DATABASE_URL = ""
    HEADERS = {}

# ==========================================
# DATABASE FUNCTIONS
# ==========================================

def save_wish(name, wish):

    response = requests.post(
        DATABASE_URL,
        headers=HEADERS,
        json={
            "guest_name": name,
            "wish": wish
        },
        timeout=15
    )

    response.raise_for_status()
    return True


def get_wishes():

    response = requests.get(
        DATABASE_URL,
        headers=HEADERS,
        params={
            "select": "id,wish",
            "order": "created_at.asc"
        },
        timeout=15
    )

    response.raise_for_status()
    return response.json()


# ==========================================
# DESIGN
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        180deg,
        #071A36,
        #123B63,
        #DCEEFF
    );
}

h1, h2, h3, p, label {
    color: white !important;
}

.main-title {
    text-align:center;
    font-size:38px;
    font-weight:900;
    color:white;
    text-shadow:0 0 20px #8DD8FF;
}

.subtitle {
    text-align:center;
    color:#D6EDFF;
    font-size:18px;
}

.winter-card {
    background:linear-gradient(135deg,#EAF6FF,#FFFFFF);
    color:#123B63;
    padding:25px;
    border-radius:22px;
    text-align:center;
    border:3px solid #A7DFFF;
    box-shadow:0 5px 20px #001B3B;
    margin:15px 0;
}

.winter-card h2,
.winter-card h3,
.winter-card p {
    color:#123B63 !important;
}

.stButton button {
    background:linear-gradient(90deg,#B7E5FF,#FFFFFF);
    color:#123B63;
    border-radius:15px;
    border:2px solid #A7DFFF;
    font-weight:bold;
    width:100%;
    padding:10px;
}

.tree-title {
    text-align:center;
    color:#D9F3E1;
    font-size:26px;
    font-weight:bold;
}

.tree-background {
    background:linear-gradient(180deg,#102C32,#163F37);
    border-radius:22px;
    padding:20px 8px;
    margin-top:15px;
}

.wish-card {
    background:linear-gradient(135deg,#245746,#38785A);
    border:2px solid #A9D8B5;
    color:white;
    border-radius:18px;
    padding:15px;
    text-align:center;
    margin:auto;
    margin-bottom:12px;
    box-shadow:0 4px 12px #071A36;
    word-wrap:break-word;
}

.wish-text {
    font-size:16px;
    color:#F0FFF3;
}

.footer {
    text-align:center;
    color:white;
    padding:15px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# SNOW EFFECT
# ==========================================

components.html("""
<div id="snow"></div>

<script>

const snow = document.getElementById("snow");

snow.style = `
position:fixed;
top:0;
left:0;
width:100%;
height:100%;
pointer-events:none;
z-index:9999;
`;

for(let i=0; i<70; i++){

    let s = document.createElement("div");

    s.innerHTML = "❄";

    s.style.position = "absolute";
    s.style.left = Math.random()*100 + "%";
    s.style.top = Math.random()*100 + "%";
    s.style.color = "white";
    s.style.opacity = Math.random();
    s.style.fontSize = (10+Math.random()*18) + "px";

    snow.appendChild(s);
}

</script>
""", height=0)

# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="main-title">
❄️ WINTER SHOW 2026 ❄️
</div>

<div class="subtitle">
✨ A Magical Winter Experience ✨
</div>

<p style="text-align:center;color:white">
Welcome to our winter wonderland! 💙
</p>
""", unsafe_allow_html=True)

st.divider()

# ==========================================
# NAVIGATION
# ==========================================

menu = st.radio(
    "Explore Our Winter World:",
    [
        "🏠 Home",
        "💌 Winter Message",
        "🌟 Winter Wish Tree"
    ],
    horizontal=False
)

# ==========================================
# HOME
# ==========================================

if menu == "🏠 Home":

    st.markdown("""
    <div class="winter-card">

        <h2>🎄 Welcome, Dear Guest! 🎄</h2>

        <p>
        Një mbrëmje magjike, plot emocione,
        buzëqeshje dhe surpriza ju pret!
        </p>

        <h2>✨ Let the Magic Begin! ✨</h2>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="winter-card">

        <h2>❄️ A Night to Remember ❄️</h2>

        <p>
        Le të ndajmë së bashku momente të bukura,
        urime të ngrohta dhe dëshira për një vit
        plot lumturi!
        </p>

        <h2>💙 Make Your Winter Wish! 💙</h2>

    </div>
    """, unsafe_allow_html=True)

    st.info(
        "Zgjidhni Winter Message ose Winter Wish Tree "
        "nga menuja për të filluar eksperiencën!"
    )

    st.balloons()

# ==========================================
# WINTER MESSAGE
# ==========================================

elif menu == "💌 Winter Message":

    st.subheader("💌 A Special Message for You")

    st.write(
        "Shkruani emrin tuaj dhe zbuloni mesazhin surprizë!"
    )

    name = st.text_input(
        "Emri juaj:",
        key="message_name"
    )

    messages = [

        "Ti je një nga yjet që e bëjnë këtë mbrëmje të shkëlqejë! ✨",

        "Le të jetë ky dimër plot dashuri dhe momente të paharrueshme! ❄️",

        "Mos ndalo kurrë së ëndërruari. Magjia fillon me ty! 🌟",

        "Buzëqeshja jote është dhurata më e bukur e kësaj mbrëmjeje! 💙",

        "Urojmë që çdo dëshirë e zemrës tënde të bëhet realitet! 🎁",

        "You are the magic of this winter! ☃️",

        "Qoftë ky vit një kapitull i ri me plot suksese dhe lumturi! 🌈",

        "Magjia e dimrit bëhet më e bukur kur e ndajmë së bashku! 💫"

    ]

    if st.button("Open My Surprise 💙"):

        if name.strip():

            st.session_state.message = random.choice(messages)
            st.session_state.message_name = name.strip()

        else:

            st.warning("Ju lutem shkruani emrin!")

    if "message" in st.session_state:

        safe_name = html.escape(
            st.session_state.message_name
        )

        safe_message = html.escape(
            st.session_state.message
        )

        st.markdown(f"""
        <div class="winter-card">

            <h2>❄️ Dear {safe_name} ❄️</h2>

            <h3>{safe_message}</h3>

            <p>
            With love, Winter Show 2026 💙
            </p>

        </div>
        """, unsafe_allow_html=True)

        st.snow()

# ==========================================
# WINTER WISH TREE
# ==========================================

elif menu == "🌟 Winter Wish Tree":

    st.markdown("""
    <div class="tree-title">
        🌟 OUR WINTER WISH TREE 🌟
    </div>

    <p style="text-align:center;color:white">
        Every wish makes our tree brighter! 💙
    </p>
    """, unsafe_allow_html=True)

    st.subheader("✨ Add Your Wish")

    guest_name = st.text_input(
        "Shkruani emrin tuaj:",
        key="wish_guest_name"
    )

    wish = st.text_area(
        "Shkruani dëshirën ose urimin tuaj:",
        placeholder="My wish for this winter is...",
        max_chars=500,
        key="wish_text"
    )

    if st.button("Add My Wish to the Tree 🌲"):

        if not database_connected:

            st.error(
                "Mungojnë SUPABASE_URL ose SUPABASE_KEY "
                "te Streamlit Cloud Secrets."
            )

        elif not guest_name.strip() or not wish.strip():

            st.warning(
                "Ju lutem plotësoni emrin dhe dëshirën!"
            )

        elif len(guest_name.strip()) > 60:

            st.warning("Emri është shumë i gjatë.")

        else:

            try:

                save_wish(
                    guest_name.strip(),
                    wish.strip()
                )

                st.success(
                    "Dëshira juaj u shtua në pemën magjike! 💙"
                )

                st.session_state.wish_text = ""

                st.rerun()

            except requests.RequestException:

                st.error(
                    "Dëshira nuk u ruajt. Kontrolloni "
                    "lidhjen me databazën dhe provoni përsëri."
                )

    st.divider()

    st.markdown("""
    <div class="tree-background">

        <div class="tree-title">
            ⭐ OUR MAGICAL TREE ⭐
        </div>

        <p style="text-align:center;color:white">
            A tree full of dreams and beautiful wishes!
        </p>

    </div>
    """, unsafe_allow_html=True)

    if database_connected:

        try:

            wishes = get_wishes()

            if not wishes:

                st.info(
                    "🌲 Be the first to add a wish!"
                )

            else:

                st.markdown("""
                <div style="
                    text-align:center;
                    font-size:35px;
                ">
                    ⭐
                </div>
                """, unsafe_allow_html=True)

                for i, item in enumerate(wishes):

                    width = min(96, 45 + i * 5)

                    safe_wish = html.escape(
                        item["wish"]
                    )

                    st.markdown(f"""

                    <div class="wish-card"
                         style="width:{width}%">

                        <div class="wish-text">
                            ❄️ {safe_wish} ❄️
                        </div>

                        <div style="color:#D9F3E1;margin-top:7px">
                            ✨
                        </div>

                    </div>

                    """, unsafe_allow_html=True)

                st.markdown("""
                <div style="
                    text-align:center;
                    font-size:50px;
                ">
                    🌲
                </div>
                """, unsafe_allow_html=True)

                st.markdown(f"""
                <p style="
                    text-align:center;
                    color:white;
                ">
                    {len(wishes)} beautiful wishes! 💙
                </p>
                """, unsafe_allow_html=True)

        except requests.RequestException:

            st.error(
                "Nuk mund të ngarkohen dëshirat. "
                "Kontrolloni konfigurimin e databazës."
            )

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<div class="footer">

❄️ Made with ❤️ by the Coding Club ❄️

<br>

WINTER SHOW 2026

<br>

✨ Let the magic stay with us! ✨

</div>
""", unsafe_allow_html=True)

