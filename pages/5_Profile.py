import streamlit as st
from theme import apply_theme

apply_theme("Profile | FitCheck AI")

st.title("Profile")
st.caption("Your saved fits, mirror drops, and preferences.")

posts = st.session_state.get("profile_posts", [])

if not posts:
    st.info("No mirror fits posted yet. Drop one on Home to see it here.")
else:
    cols = st.columns(3)
    for idx, post in enumerate(posts):
        with cols[idx % 3]:
            st.image(post["image"], use_container_width=True)
            st.markdown(f"**{post['vibe']}**")
            st.write(post["caption"])
            st.caption(post["hype"])
