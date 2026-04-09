import streamlit as st
from PIL import Image
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def page_header(logo_path: str, title: str, subtitle: str, logo_width: int = 70):
    full_logo_path = BASE_DIR / logo_path
    logo = Image.open(full_logo_path)

    col1, col2 = st.columns([1, 7])

    with col1:
        st.image(logo, width=logo_width)

    with col2:
        st.markdown(
            f"""
            <div style="padding-top: 8px;">
                <div style="font-size: 2.1rem; font-weight: 700; color: #1f2937;">
                    {title}
                </div>
                <div style="font-size: 1rem; color: #6b7280;">
                    {subtitle}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )