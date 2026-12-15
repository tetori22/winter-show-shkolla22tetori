
import streamlit as st
import random
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Winter Show 2026 ❄️",
    page_icon="❄️",
    layout="centered"
)

# ---------------- DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(180deg, #071A36, #123B63, #DCEEFF);
    color: white;
}
h1, h2, h3, p, label {
    color: white !important;
}
.main-title {
    text-align:center;
    font-size:42px;
    font-weight:900;
    color:#FFFFFF;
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
.winter-card h2, .winter-card p {
    color:#123B63 !important;
}
.stButton button {
    background:linear-gradient(90deg,#B7E5FF,#FFFFFF);
    color:#123B63;
    border-radius:15px;
    border:2px solid #A7DFFF;
    font-weight:bold;
    width:100%;
}
.stButton button:hover {
    background:#80CFFF;
    color:#071A36;
}
</style>
""", unsafe_allow_html=True)

# Efek bore
components.html("""
<div id="snow" style="position:fixed;top:0;left:0;
width:100%;height:100%;pointer-events:none;z-index:9999;"></div>
<script>
const snow=document.getElementById("snow");
for(let i=0;i<65;i++){
 let s=document.createElement("div");
 s.innerHTML="❄";
 s.style.position="absolute";
 s.style.left=Math.random()*100+"%";
 s.style.top=Math.random()*100+"%";
 s.style.color="white";
 s.style.opacity=Math.random();
 s.style.fontSize=(10+Math.random()*18)+"px";
 snow.appendChild(s);
}
</script>
""", height=0)

# ---------------- HEADER ----------------

st.markdown("""
<div class="main-title">❄️ WINTER SHOW 2026 ❄️</div>
<div class="subtitle">✨ A Magical Winter Experience ✨</div>
<p style="text-align:center">
Welcome to our winter wonderland! 💙
</p>
""", unsafe_allow_html=True)

st.divider()

# ---------------- MENU ----------------

menu = st.radio(
    "Zgjidhni eksperiencën tuaj:",
    [
        "🏠 Home",
        "💌 Winter Message",
        "☃️ Winter Quiz",
        "🌟 Winter Wish Tree",
        "🔮 Winter Fortune",
        "📸 Winter Memories"
    ],
    horizontal=False
)

# ---------------- HOME ----------------

if menu == "🏠 Home":

    st.markdown("""
    <div class="winter-card">
    <h2>🎄 Welcome, Dear Guest! 🎄</h2>
    <p>Një mbrëmje magjike, plot emocione,
    buzëqeshje dhe surpriza ju pret!</p>
    <h1>✨ Let the magic begin! ✨</h1>
    </div>
    """, unsafe_allow_html=True)

    st.info("Zgjidhni një nga aktivitetet më sipër dhe bëhuni pjesë e magjisë së dimrit!")

    st.balloons()

# ---------------- WINTER MESSAGE ----------------

elif menu == "💌 Winter Message":

    st.subheader("💌 A Special Message for You")

    name = st.text_input("Shkruani emrin tuaj:")

    messages = [
        "Ti je një nga yjet që e bëjnë këtë mbrëmje të shkëlqejë! ✨",
        "Le të jetë ky dimër plot dashuri dhe momente të paharrueshme! ❄️",
        "Mos ndalo kurrë së ëndërruari. Magjia fillon me ty! 🌟",
        "Buzëqeshja jote është dhurata më e bukur e kësaj mbrëmjeje! 💙",
        "Urojmë që çdo dëshirë e zemrës tënde të bëhet realitet! 🎁",
        "You are the magic of this winter! ☃️"
    ]

    if st.button("Open My Surprise 💙"):
        if name.strip():
            st.session_state.message = random.choice(messages)
            st.session_state.message_name = name.strip()
        else:
            st.warning("Ju lutem shkruani emrin!")

    if "message" in st.session_state:
        st.markdown(f"""
        <div class="winter-card">
        <h2>❄️ Dear {st.session_state.message_name} ❄️</h2>
        <h3>{st.session_state.message}</h3>
        <p>With love, Winter Show 2026 💙</p>
        </div>
        """, unsafe_allow_html=True)

# ---------------- WINTER QUIZ ----------------

elif menu == "☃️ Winter Quiz":

    st.subheader("☃️ How Much Do You Know About Winter?")

    questions = [
        {
            "q":"Cili është muaji i parë i dimrit?",
            "options":["Dhjetor","Janar","Shkurt"],
            "answer":"Dhjetor"
        },
        {
            "q":"Cila është ngjyra më e lidhur me borën?",
            "options":["E kuqe","E bardhë","E gjelbër"],
            "answer":"E bardhë"
        },
        {
            "q":"Cila kafshë lidhet shpesh me Polin e Veriut?",
            "options":["Pinguini","Ariu polar","Luani"],
            "answer":"Ariu polar"
        },
        {
            "q":"Në cilën stinë festohet Krishtlindja?",
            "options":["Pranverë","Verë","Dimër"],
            "answer":"Dimër"
        },
        {
            "q":"Çfarë formon uji kur ngrin?",
            "options":["Akull","Avull","Rërë"],
            "answer":"Akull"
        }
    ]

    if "quiz_submitted" not in st.session_state:
        st.session_state.quiz_submitted = False

    with st.form("winter_quiz"):
        player = st.text_input("Emri juaj:")

        answers = []

        for i, q in enumerate(questions):
            st.markdown(f"**{i+1}. {q['q']}**")
            ans = st.radio(
                "Zgjidhni përgjigjen:",
                q["options"],
                key=f"question_{i}"
            )
            answers.append(ans)

        submit = st.form_submit_button("Submit My Answers ☃️")

    if submit:
        if not player.strip():
            st.warning("Shkruani emrin tuaj!")
        else:
            score = sum(
                answers[i] == questions[i]["answer"]
                for i in range(len(questions))
            )

            st.session_state.quiz_submitted = True
            st.session_state.quiz_score = score
            st.session_state.quiz_player = player

    if st.session_state.quiz_submitted:
        score = st.session_state.quiz_score

        st.markdown(f"""
        <div class="winter-card">
        <h2>🎉 Congratulations {st.session_state.quiz_player}!</h2>
        <h1>{score}/5 ⭐</h1>
        <h3>{"Winter Champion! 🏆" if score==5 else "Well Done! ❄️"}</h3>
        <p>Thank you for playing!</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Play Again 🔄"):
            st.session_state.quiz_submitted = False
            st.rerun()

# ---------------- WISH TREE ----------------

elif menu == "🌟 Winter Wish Tree":

    st.subheader("🌟 Make a Winter Wish")

    st.write("Çdo dëshirë është një yll që ndriçon këtë mbrëmje!")

    wish_name = st.text_input("Emri juaj:", key="wish_name")

    wish = st.text_area(
        "Cila është dëshira juaj për vitin e ri?",
        key="wish_text"
    )

    if st.button("Add My Wish 🌟"):
        if wish_name.strip() and wish.strip():
            if "wishes" not in st.session_state:
                st.session_state.wishes = []

            st.session_state.wishes.append({
                "name": wish_name.strip(),
                "wish": wish.strip()
            })

            st.success("Dëshira juaj u shtua në pemën tonë magjike! 💙")
        else:
            st.warning("Plotësoni emrin dhe dëshirën!")

    st.divider()
    st.subheader("✨ Our Winter Wish Tree ✨")

    for item in st.session_state.get("wishes", []):
        st.markdown(f"""
        <div class="winter-card">
        <h3>⭐ {item['name']} ⭐</h3>
        <p>{item['wish']}</p>
        </div>
        """, unsafe_allow_html=True)

# ---------------- WINTER FORTUNE ----------------

elif menu == "🔮 Winter Fortune":

    st.subheader("🔮 Discover Your Winter Fortune")

    fortunes = [
        "Një surprizë e bukur po vjen drejt teje! 🎁",
        "Ky vit do të të sjellë mundësi të reja! 🌟",
        "Një ëndërr e madhe pret të realizohet! 💙",
        "Do të takosh njerëz që do të të frymëzojnë! ❄️",
        "Mos ki frikë të ndjekësh pasionin tënd! ✨",
        "Lumturia gjendet në momentet e vogla! ☃️",
        "Një aventurë e paharrueshme të pret! 🌈"
    ]

    if st.button("Reveal My Fortune ✨"):
        st.session_state.fortune = random.choice(fortunes)

    if "fortune" in st.session_state:
        st.markdown(f"""
        <div class="winter-card">
        <h1>🔮 YOUR WINTER FORTUNE 🔮</h1>
        <h2>{st.session_state.fortune}</h2>
        </div>
        """, unsafe_allow_html=True)

# ---------------- WINTER MEMORIES ----------------

elif menu == "📸 Winter Memories":

    st.subheader("📸 Leave a Winter Memory")

    memory_name = st.text_input("Emri juaj:", key="memory_name")

    memory = st.text_area(
        "Shkruani një dedikim ose kujtim nga kjo mbrëmje:",
        key="memory_text"
    )

    if st.button("Share My Memory 💙"):
        if memory_name.strip() and memory.strip():

            if "memories" not in st.session_state:
                st.session_state.memories = []

            st.session_state.memories.append({
                "name":memory_name.strip(),
                "text":memory.strip()
            })

            st.success("Faleminderit që ndatë kujtimin tuaj! 💙")
        else:
            st.warning("Plotësoni të dyja fushat!")

    st.divider()
    st.subheader("💙 Memories of Our Winter Show")

    for item in st.session_state.get("memories", []):
        st.markdown(f"""
        <div class="winter-card">
        <h3>💌 {item['name']}</h3>
        <p>{item['text']}</p>
        </div>
        """, unsafe_allow_html=True)

# ---------------- FOOTER ----------------

st.divider()

st.markdown("""
<p style="text-align:center">
❄️ Made with ❤️ by the Coding Club ❄️<br>
WINTER SHOW 2026<br>
✨ Let the magic stay with us! ✨
</p>
""", unsafe_allow_html=True)
