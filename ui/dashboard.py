from __future__ import annotations

import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


def render_dashboard(analytics, rfm):
    st.subheader("Executive overview")
    st.caption("Operational view of revenue, customer value, seasonality and retention risk.")

    c1, c2 = st.columns(2)
    with c1:
        seg = analytics["segment_summary"]
        fig = px.bar(seg, x="Customer_segment", y="Customers", text_auto=True, title="Customer segments")
        fig.update_layout(xaxis_title=None, yaxis_title="Customers")
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        monthly = analytics["monthly"]
        fig = px.line(monthly, x="YearMonth", y="Revenue", markers=True, title="Monthly revenue")
        st.plotly_chart(fig, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        country = analytics["country_sales"].head(10)
        fig = px.bar(country.sort_values("Orders"), x="Orders", y="Country", orientation="h", title="Top countries by orders")
        st.plotly_chart(fig, use_container_width=True)
    with c4:
        clusters = analytics["cluster_summary"]
        fig = px.scatter(
            rfm,
            x="Recency",
            y="Frequency",
            size="Monetary",
            color="Customer_segment",
            hover_data=["CustomerID", "RFM_Score"],
            title="Customer value map",
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Cluster summary")
    st.dataframe(analytics["cluster_summary"], use_container_width=True, hide_index=True)
