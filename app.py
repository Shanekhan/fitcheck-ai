import streamlit as st

st.set_page_config(
    page_title="FitCheck AI",
    layout="wide",
)

st.markdown(
    """
    <style>
        .stApp {
            background-color: #FAF7F2;
            color: #1A1A1A;
        }
        .brand-title {
            font-size: 2.8rem;
            font-weight: 700;
            letter-spacing: -0.03em;
            margin-bottom: 0.25rem;
        }
        .brand-subtitle {
            font-size: 1rem;
            color: #5C5346;
            margin-bottom: 2rem;
        }
        .card {
            background-color: #FFFFFF;
            border: 1px solid #E6DFD5;
            border-radius: 10px;
            padding: 1.25rem;
        }
        .card-title {
            font-weight: 600;
            font-size: 1.05rem;
            margin-bottom: 0.4rem;
        }
        .card-copy {
            color: #5C5346;
            font-size: 0.92rem;
            line-height: 1.5;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="brand-title">FitCheck AI</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="brand-subtitle">Wardrobe intelligence, occasion styling, and Pakistani retail discovery.</div>',
    unsafe_allow_html=True,
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        """
        <div class="card">
            <div class="card-title">My Wardrobe</div>
            <div class="card-copy">Upload garments and store auto-detected category, color, and style metadata.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        """
        <div class="card">
            <div class="card-title">AI Stylist</div>
            <div class="card-copy">Generate outfits for tomorrow's occasion, weather, and budget with explanations.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col3:
    st.markdown(
        """
        <div class="card">
            <div class="card-title">Shop</div>
            <div class="card-copy">Match missing pieces against Pakistani retailers including Sapphire, Khaadi, and J.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.divider()
st.subheader("Navigation")
st.write("Use the left sidebar to switch between My Wardrobe, AI Stylist, StyleMatch, Shop, and Profile.")
