import streamlit as st
import plotly.express as px
from database import get_all_leads, get_all_customers, get_all_deals
from style import load_css
st.set_page_config(
    page_title="Dashboard | LeadFlow CRM",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)
load_css()

st.markdown('<div class="page-title">Analytics Dashboard</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="page-subtitle">Monitor lead conversion, customer growth, and deal revenue.</div>',
    unsafe_allow_html=True
)

leads_df = get_all_leads()
customers_df = get_all_customers()
deals_df = get_all_deals()

total_leads = len(leads_df)
total_customers = len(customers_df)
converted_leads = len(leads_df[leads_df["status"] == "Converted"]) if not leads_df.empty else 0
total_revenue = deals_df["amount"].sum() if not deals_df.empty else 0.0

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Leads", total_leads)
col2.metric("Total Customers", total_customers)
col3.metric("Converted Leads", converted_leads)
col4.metric("Revenue", f"${total_revenue:,.0f}")

st.markdown("<br>", unsafe_allow_html=True)

if not leads_df.empty:
    col1, col2 = st.columns(2)

    with col1:
        source_counts = leads_df["source"].value_counts().reset_index()
        source_counts.columns = ["Source", "Count"]

        fig_source = px.bar(
            source_counts,
            x="Source",
            y="Count",
            title="Lead Sources"
        )
        fig_source.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            margin=dict(l=20, r=20, t=50, b=20)
        )
        st.plotly_chart(fig_source, use_container_width=True)

    with col2:
        status_counts = leads_df["status"].value_counts().reset_index()
        status_counts.columns = ["Status", "Count"]

        fig_status = px.pie(
            status_counts,
            names="Status",
            values="Count",
            title="Lead Status Distribution",
            hole=0.45
        )
        fig_status.update_layout(
            paper_bgcolor="white",
            margin=dict(l=20, r=20, t=50, b=20)
        )
        st.plotly_chart(fig_status, use_container_width=True)

if not deals_df.empty:
    stage_revenue = deals_df.groupby("stage", as_index=False)["amount"].sum()

    fig_revenue = px.bar(
        stage_revenue,
        x="stage",
        y="amount",
        title="Revenue by Deal Stage"
    )
    fig_revenue.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        margin=dict(l=20, r=20, t=50, b=20)
    )
    st.plotly_chart(fig_revenue, use_container_width=True)

st.markdown("### Recent Data")

col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Recent Leads")
    if not leads_df.empty:
        st.dataframe(leads_df.head(5), use_container_width=True)
    else:
        st.info("No leads available.")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Recent Deals")
    if not deals_df.empty:
        st.dataframe(deals_df.head(5), use_container_width=True)
    else:
        st.info("No deals available.")
    st.markdown('</div>', unsafe_allow_html=True)