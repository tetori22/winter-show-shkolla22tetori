
# ==========================================
# WINTER WISH TREE
# ==========================================

# Ruajtja e dëshirave në sesion
if "wishes" not in st.session_state:
    st.session_state.wishes = []

def add_wish():
    name = st.session_state.get("wish_guest_name", "").strip()
    wish = st.session_state.get("wish_text", "").strip()

    if not name or not wish:
        st.session_state.wish_error = "Ju lutem plotësoni emrin dhe dëshirën!"
        return

    if len(name) > 60:
        st.session_state.wish_error = "Emri është shumë i gjatë!"
        return

    st.session_state.wishes.append(wish)

    st.session_state.wish_error = ""
    st.session_state.wish_success = "Dëshira juaj u shtua në pemën magjike! 💙"

    # Pastro kutinë përpara rindërtimit të faqes
    st.session_state.wish_text = ""


elif_placeholder = None

if menu == "🌟 Winter Wish Tree":

    st.markdown("""
    <div class="tree-title">
        🌟 OUR WINTER WISH TREE 🌟
    </div>

    <p style="text-align:center;color:white">
        Every wish makes our tree brighter! 💙
    </p>
    """, unsafe_allow_html=True)

    st.subheader("✨ Add Your Wish")

    st.text_input(
        "Shkruani emrin tuaj:",
        key="wish_guest_name"
    )

    st.text_area(
        "Shkruani dëshirën ose urimin tuaj:",
        placeholder="My wish for this winter is...",
        max_chars=500,
        key="wish_text"
    )

    st.button(
        "Add My Wish to the Tree 🌲",
        on_click=add_wish,
        use_container_width=True
    )

    if st.session_state.get("wish_error"):
        st.warning(st.session_state.wish_error)

    if st.session_state.get("wish_success"):
        st.success(st.session_state.wish_success)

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

    if not st.session_state.wishes:

        st.info("🌲 Be the first to add a wish!")

    else:

        st.markdown("""
        <div style="text-align:center;font-size:35px;">
            ⭐
        </div>
        """, unsafe_allow_html=True)

        for i, item in enumerate(st.session_state.wishes):

            width = min(96, 45 + i * 5)
            safe_wish = html.escape(item)

            st.markdown(f"""
            <div class="wish-card" style="width:{width}%">
                <div class="wish-text">
                    ❄️ {safe_wish} ❄️
                </div>
                <div style="color:#D9F3E1;margin-top:7px">
                    ✨
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("""
        <div style="text-align:center;font-size:50px;">
            🌲
        </div>
        """, unsafe_allow_html=True)

        st.caption(
            f"Total wishes: {len(st.session_state.wishes)} 🌟"
        )
