from __future__ import annotations

import streamlit as st

from src.analytics import build_analytics
from src.data_pipeline import load_transactions, validate_columns
from src.rfm import build_rfm
from ui.components import render_sidebar, render_kpis, render_downloads
from ui.dashboard import render_dashboard
from ui.customers import render_customers
from ui.products import render_products
from ui.quality import render_quality

st.set_page_config(
    page_title="Customer Intelligence | RFM Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


def inject_css() -> None:
    st.markdown(
        """
        <style>
        .block-container { padding-top: 1.4rem; padding-bottom: 2rem; max-width: 1500px; }
        [data-testid="stMetric"] { border: 1px solid rgba(128,128,128,.20); border-radius: 14px; padding: 14px; background: rgba(128,128,128,.04); }
        .section-title { font-size: 1.25rem; font-weight: 700; margin: .6rem 0 .8rem; }
        .muted { color: #6b7280; font-size: .92rem; }
        </style>
        """,
        unsafe_allow_html=True,
    )


@st.cache_data(show_spinner=False)
def process_file(file_bytes: bytes, file_name: str, n_clusters: int, include_returns: bool):
    raw = load_transactions(file_bytes, file_name)
    validate_columns(raw)
    rfm, clean = build_rfm(raw, n_clusters=n_clusters, include_returns=include_returns)
    analytics = build_analytics(clean, rfm)
    return clean, rfm, analytics


def main() -> None:
    inject_css()
    st.title("Customer Intelligence Platform")
    st.caption("Production-style Streamlit implementation of the supplied Customer_RFM.ipynb workflow.")

    file_bytes, file_name, n_clusters, include_returns = render_sidebar()
    if not file_bytes:
        st.info("Upload the transaction CSV to start. The notebook expects a file named `data.csv` with the UCI Online Retail columns.")
        st.stop()

    try:
        with st.spinner("Running data validation, RFM scoring and customer clustering…"):
            clean, rfm, analytics = process_file(file_bytes, file_name, n_clusters, include_returns)
    except Exception as exc:
        st.error(f"Unable to process the dataset: {exc}")
        st.stop()

    render_kpis(analytics["kpis"])

    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        ["Overview", "Customers & RFM", "Products", "Data Quality", "Exports"]
    )
    with tab1:
        render_dashboard(analytics, rfm)
    with tab2:
        render_customers(rfm, analytics)
    with tab3:
        render_products(analytics)
    with tab4:
        render_quality(analytics)
    with tab5:
        render_downloads(clean, rfm)


if __name__ == "__main__":
    main()
