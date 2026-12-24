import random
import streamlit as st
from theme import GENZ_COPY, apply_theme

apply_theme("FitCheck AI")

if "profile_posts" not in st.session_state:
    st.session_state.profile_posts = []

st.markdown(f'<span class="pill">{GENZ_COPY["brand_tag"]}</span>', unsafe_allow_html=True)
st.markdown(f"# {GENZ_COPY['greeting']}")
st.markdown(
    '<p class="muted">Pakistan-only stores, men & women fits, zero gatekeeping.</p>',
    unsafe_allow_html=True,
)

st.markdown(
    f"""
    <div class="hero-card">
        <div class="editorial-serif" style="font-size: 2rem; color: #FAF7F2; margin-bottom: 0.4rem;">
            Tomorrow's fit is already figured out.
        </div>
        <div style="color: #E8D8C4; font-size: 0.95rem;">
            Check your closet first, then pull missing pieces from Sapphire, Khaadi, Gul Ahmed, Outfitters, Breakout, or J.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.write("")
left, right = st.columns([1.15, 1], gap="large")

with left:
    st.markdown('<div class="surface-card">', unsafe_allow_html=True)
    st.markdown(f"### {GENZ_COPY['mirror_title']}")
    st.markdown(f'<p class="muted">{GENZ_COPY["mirror_sub"]}</p>', unsafe_allow_html=True)

    uploaded_fit = st.file_uploader(
        "Upload mirror pic",
        type=["png", "jpg", "jpeg", "webp"],
        label_visibility="collapsed",
    )
    caption = st.text_input("Caption", placeholder="e.g. uni fit, lowkey obsessed")
    vibe = st.selectbox(
        "Vibe check",
        ["Clean girl", "Old money", "Desi streetwear", "Quiet luxury", "Soft launch"],
    )

    if uploaded_fit is not None:
        st.image(uploaded_fit, use_container_width=True)
        hype = random.choice(GENZ_COPY["hype_lines"])
        st.markdown(f"**AI Verdict:** {hype}")

        if st.button(GENZ_COPY["post_btn"]):
            st.session_state.profile_posts.insert(
                0,
                {
                    "image": uploaded_fit.getvalue(),
                    "caption": caption.strip() or "No caption, just vibes.",
                    "vibe": vibe,
                    "hype": hype,
                },
            )
            st.success("Posted to your profile. Check Profile tab.")
    else:
        st.info("Upload a mirror photo to trigger the AI hype check.")
    st.markdown("</div>", unsafe_allow_html=True)

with right:
    st.markdown('<div class="surface-card">', unsafe_allow_html=True)
    st.markdown("### Quick Routes")
    st.write("- **My Wardrobe:** Auto-tag your rotation.")
    st.write("- **AI Stylist:** Occasion fits + why they hit.")
    st.write("- **StyleMatch:** Pinterest boards to closet picks.")
    st.write("- **Shop:** PKR price checks across PK brands.")
    st.write("- **Profile:** Your posted fits & saved looks.")
    st.divider()
    st.markdown("### Posted Fits")
    st.caption(f"{len(st.session_state.profile_posts)} live on profile")
    for post in st.session_state.profile_posts[:2]:
        st.image(post["image"], use_container_width=True)
        st.write(f"**{post['vibe']}** — {post['caption']}")
        st.caption(post["hype"])
    st.markdown("</div>", unsafe_allow_html=True)
