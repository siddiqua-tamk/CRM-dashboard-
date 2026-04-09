import streamlit as st
from database import add_deal, get_all_deals, get_all_customers, delete_deal
from style import load_css
st.set_page_config(
    page_title="Deals | LeadFlow CRM",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)
load_css()

st.markdown('<div class="page-title">Deals Management</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="page-subtitle">Track deal stages, value, and customer opportunities.</div>',
    unsafe_allow_html=True
)

customers_df = get_all_customers()

if customers_df.empty:
    st.warning("Please add customers first before creating deals.")
else:
    with st.expander("Add New Deal", expanded=True):
        with st.form("add_deal_form", clear_on_submit=True):
            customer_options = {
                f"{row['customer_id']} - {row['name']}": row["customer_id"]
                for _, row in customers_df.iterrows()
            }

            selected_customer_label = st.selectbox("Select Customer", list(customer_options.keys()))
            amount = st.number_input("Deal Amount", min_value=0.0, step=100.0)
            stage = st.selectbox("Deal Stage", ["New", "Negotiation", "Won", "Lost"])
            close_date = st.date_input("Expected Close Date")

            submitted = st.form_submit_button("Add Deal")

            if submitted:
                customer_id = customer_options[selected_customer_label]
                add_deal(customer_id, amount, stage, str(close_date))
                st.success("Deal added successfully.")
                st.rerun()

st.markdown("### Deal Records")

deals_df = get_all_deals()

if deals_df.empty:
    st.info("No deals found.")
else:
    stage_filter = st.selectbox(
        "Filter by Stage",
        ["All"] + sorted(deals_df["stage"].dropna().unique().tolist())
    )

    filtered_df = deals_df.copy()

    if stage_filter != "All":
        filtered_df = filtered_df[filtered_df["stage"] == stage_filter]

    st.dataframe(filtered_df, use_container_width=True, height=400)

    col1, col2 = st.columns([1, 1])

    with col1:
        st.download_button(
            "Download CSV",
            filtered_df.to_csv(index=False),
            "deals.csv",
            "text/csv"
        )

    with col2:
        if not filtered_df.empty:
            deal_id = st.selectbox("Select deal to delete", filtered_df["deal_id"].tolist())
            if st.button("Delete Selected Deal"):
                delete_deal(deal_id)
                st.success("Deal deleted successfully.")
                st.rerun()