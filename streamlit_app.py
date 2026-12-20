        st.markdown(
            "<div style='text-align:center;font-size:7rem;filter:drop-shadow(0 0 22px rgba(226,204,145,.35));'>🎁</div>",
            unsafe_allow_html=True,
        )
        if st.button("✨ Zbulo surprizën", use_container_width=True):
            st.session_state.surprise = random.choice(urime_surprize)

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
