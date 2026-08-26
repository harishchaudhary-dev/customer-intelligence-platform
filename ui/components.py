from __future__ import annotations

import io
import streamlit as st


def render_sidebar():
    with st.sidebar:
        st.header("Controls")
        uploaded = st.file_uploader("Transaction CSV", type=["csv"], help="Upload the CSV used by Customer_RFM.ipynb.")
        n_clusters = st.slider("Number of customer clusters", min_value=2, max_value=8, value=4)
        include_returns = st.toggle("Include returns/refunds in RFM", value=True)
        st.divider()
        st.caption("RFM scoring uses the notebook's 15% / 28% / 57% business weighting. The implementation fixes the notebook's monetary-rank typo.")
    if not uploaded:
        return None, None, n_clusters, include_returns
    return uploaded.getvalue(), uploaded.name, n_clusters, include_returns


def render_kpis(kpis: dict) -> None:
    cols = st.columns(4)
    items = [
        ("Customers", f"{kpis['Customers']:,}"),
        ("Orders", f"{kpis['Orders']:,}"),
        ("Revenue", f"£{kpis['Revenue']:,.0f}"),
        ("Return Rate", f"{kpis['Return Rate']:.2f}%"),
    ]
    for col, (label, value) in zip(cols, items):
        col.metric(label, value)


def render_downloads(clean, rfm):
    st.subheader("Export results")
    left, right = st.columns(2)
    with left:
        st.download_button(
            "Download cleaned transactions",
            data=clean.to_csv(index=False).encode("utf-8"),
            file_name="cleaned_transactions.csv",
            mime="text/csv",
            use_container_width=True,
        )
    with right:
        st.download_button(
            "Download RFM customer segments",
            data=rfm.to_csv(index=False).encode("utf-8"),
            file_name="customer_rfm_segments.csv",
            mime="text/csv",
            use_container_width=True,
        )
