import streamlit as st

PALETTE = {
    "burgundy": "#561C24",
    "maroon": "#6D2932",
    "taupe": "#C7B7A3",
    "sand": "#E8D8C4",
    "cream": "#FAF7F2",
    "ink": "#241416",
    "muted": "#6B5B5E",
}

GENZ_COPY = {
    "brand_tag": "YOUR CLOSET, BUT MAKE IT MAIN CHARACTER",
    "greeting": "Fit check time, bestie.",
    "hero_cta": "Style me for tomorrow",
    "mirror_title": "Mirror Check",
    "mirror_sub": "Drop your fit, get the real verdict, post it if it slaps.",
    "post_btn": "Post to Profile",
    "hype_lines": [
        "Okay no notes. This fit is actually unhinged in the best way.",
        "Ate and left zero crumbs. The proportions are doing heavy lifting.",
        "Main character energy unlocked. Would double-tap immediately.",
        "Low effort on paper, high-key elite in motion.",
    ],
}


def apply_theme(page_title: str = "FitCheck AI") -> None:
    st.set_page_config(page_title=page_title, layout="wide")
    st.markdown(
        f"""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

            .stApp {{
                background: linear-gradient(180deg, {PALETTE["sand"]} 0%, {PALETTE["cream"]} 38%, {PALETTE["cream"]} 100%);
                color: {PALETTE["ink"]};
                font-family: 'Plus Jakarta Sans', sans-serif;
            }}
            h1, h2, h3, .editorial-serif {{
                font-family: 'Cormorant Garamond', serif;
                color: {PALETTE["ink"]};
                letter-spacing: -0.01em;
            }}
            .hero-card {{
                background: linear-gradient(135deg, {PALETTE["burgundy"]} 0%, {PALETTE["maroon"]} 100%);
                color: {PALETTE["cream"]};
                border-radius: 22px;
                padding: 2rem;
                border: 1px solid rgba(232, 216, 196, 0.25);
            }}
            .surface-card {{
                background-color: rgba(250, 247, 242, 0.92);
                border: 1px solid {PALETTE["taupe"]};
                border-radius: 18px;
                padding: 1.25rem;
            }}
            .pill {{
                display: inline-block;
                background-color: {PALETTE["sand"]};
                color: {PALETTE["burgundy"]};
                border: 1px solid {PALETTE["taupe"]};
                border-radius: 999px;
                padding: 0.25rem 0.75rem;
                font-size: 0.78rem;
                font-weight: 600;
                margin-bottom: 0.75rem;
            }}
            .muted {{
                color: {PALETTE["muted"]};
                font-size: 0.92rem;
            }}
            .stButton > button {{
                background-color: {PALETTE["burgundy"]};
                color: {PALETTE["cream"]};
                border: none;
                border-radius: 999px;
                padding: 0.55rem 1.25rem;
                font-weight: 600;
            }}
            .stButton > button:hover {{
                background-color: {PALETTE["maroon"]};
                color: {PALETTE["cream"]};
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )
