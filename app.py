import streamlit as st
from style import load_css
import base64


def image_to_base64(path):
    with open(path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()


st.set_page_config(
    page_title="LeadFlow CRM Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_css()

with st.sidebar:
    st.markdown("## LeadFlow CRM")
    st.markdown("Manage Leads, Customers, Deals, and Analytics.")

st.markdown('<div class="page-title">LeadFlow CRM Dashboard</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="page-subtitle">Track Leads, Customers, Deals, and Revenue in one clean dashboard.</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="card">
    <h4 style="margin-top:0;">Welcome</h4>
    <p>
        This mini CRM system helps manage leads, customers, and deals in one place.
        Use the sidebar to open each section.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("### Project Highlights")

img1 = image_to_base64("assets/pic1.jpg")
img2 = image_to_base64("assets/pic2.jpg")
img3 = image_to_base64("assets/pic3.jpg")

col1, col2, col3 = st.columns(3)

card_style = """
    background: white;
    border-radius: 18px;
    overflow: hidden;
    border: 1px solid #e5e7eb;
    box-shadow: 0 4px 10px rgba(0, 0, 0, 0.03);
"""

img_style = """
    width: 100%;
    height: 260px;
    object-fit: cover;
    display: block;
"""

caption_style = """
    padding: 12px 14px;
    font-size: 16px;
    color: #4b5563;
    font-weight: 500;
"""

with col1:
    st.markdown(f"""
    <div style="{card_style}">
        <img src="data:image/jpeg;base64,{img1}" style="{img_style}">
        <div style="{caption_style}">Planning and interface design</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div style="{card_style}">
        <img src="data:image/jpeg;base64,{img2}" style="{img_style}">
        <div style="{caption_style}">Analytics and decision-making</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div style="{card_style}">
        <img src="data:image/jpeg;base64,{img3}" style="{img_style}">
        <div style="{caption_style}">Workflow</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

feature1, feature2, feature3 = st.columns(3)

with feature1:
    st.markdown("""
    <div class="card">
        <h4>Lead Tracking</h4>
        <p>Manage new leads, sources, and contact status in one place.</p>
    </div>
    """, unsafe_allow_html=True)

with feature2:
    st.markdown("""
    <div class="card">
        <h4>Customer Records</h4>
        <p>Store customer details and keep your relationship data organized.</p>
    </div>
    """, unsafe_allow_html=True)

with feature3:
    st.markdown("""
    <div class="card">
        <h4>Deal Insights</h4>
        <p>Track deal stages, revenue, and overall business performance.</p>
    </div>
    """, unsafe_allow_html=True)