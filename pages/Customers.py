import streamlit as st
from database import add_lead, get_all_leads, delete_lead
from style import load_css
st.set_page_config(
    page_title="Customers | LeadFlow CRM",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_css()

st.markdown('<div class="page-title">Leads Management</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="page-subtitle">Add, filter, and manage incoming leads.</div>',
    unsafe_allow_html=True
)

with st.expander("Add New Lead", expanded=True):
    with st.form("add_lead_form", clear_on_submit=True):
        col1, col2 = st.columns(2)

        with col1:
            name = st.text_input("Name")
            email = st.text_input("Email")
            phone = st.text_input("Phone")
            source = st.selectbox("Source", ["Website", "LinkedIn", "Instagram", "Referral", "Other"])

        with col2:
            status = st.selectbox("Status", ["New", "Contacted", "Qualified", "Converted", "Lost"])
            assigned_to = st.text_input("Assigned To")
            created_date = st.date_input("Created Date")

        submitted = st.form_submit_button("Add Lead")

        if submitted:
            if not name.strip():
                st.error("Name is required.")
            else:
                add_lead(
                    name.strip(),
                    email.strip(),
                    phone.strip(),
                    source,
                    status,
                    assigned_to.strip(),
                    str(created_date)
                )
                st.success("Lead added successfully.")
                st.rerun()

st.markdown("### Lead Records")

leads_df = get_all_leads()

if leads_df.empty:
    st.info("No leads found.")
else:
    col1, col2 = st.columns(2)

    with col1:
        source_filter = st.selectbox(
            "Filter by Source",
            ["All"] + sorted(leads_df["source"].dropna().unique().tolist())
        )

    with col2:
        status_filter = st.selectbox(
            "Filter by Status",
            ["All"] + sorted(leads_df["status"].dropna().unique().tolist())
        )

    filtered_df = leads_df.copy()

    if source_filter != "All":
        filtered_df = filtered_df[filtered_df["source"] == source_filter]

    if status_filter != "All":
        filtered_df = filtered_df[filtered_df["status"] == status_filter]

    st.dataframe(filtered_df, use_container_width=True, height=400)

    col3, col4 = st.columns([1, 1])

    with col3:
        st.download_button(
            "Download CSV",
            filtered_df.to_csv(index=False),
            "leads.csv",
            "text/csv"
        )

    with col4:
        if not filtered_df.empty:
            lead_id = st.selectbox("Select lead to delete", filtered_df["lead_id"].tolist())
            if st.button("Delete Selected Lead"):
                delete_lead(lead_id)
                st.success("Lead deleted successfully.")
                st.rerun()