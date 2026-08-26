from __future__ import annotations

import plotly.express as px
import streamlit as st


def render_customers(rfm, analytics):
    st.subheader("Customer & RFM intelligence")
    segments = ["All"] + sorted(rfm["Customer_segment"].dropna().unique().tolist())
    selected = st.selectbox("Customer segment", segments)
    min_score, max_score = float(rfm["RFM_Score"].min()), float(rfm["RFM_Score"].max())
    score_range = st.slider("RFM score", min_score, max_score, (min_score, max_score))
    search = st.text_input("Customer ID search")

    view = rfm.loc[rfm["RFM_Score"].between(score_range[0], score_range[1])].copy()
    if selected != "All":
        view = view.loc[view["Customer_segment"] == selected]
    if search.strip():
        view = view.loc[view["CustomerID"].astype(str).str.contains(search.strip(), regex=False)]

    c1, c2 = st.columns(2)
    with c1:
        fig = px.histogram(view, x="RFM_Score", nbins=20, title="RFM score distribution")
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        fig = px.scatter(view, x="Recency", y="Monetary", size="Frequency", color="Customer_segment", hover_data=["CustomerID"])
        st.plotly_chart(fig, use_container_width=True)

    columns = ["CustomerID", "Recency", "Frequency", "Monetary", "Quantity", "Average_Transaction_Value", "RFM_Score", "Cluster", "Customer_segment"]
    st.caption(f"Showing {len(view):,} customers")
    st.dataframe(view[columns].sort_values("RFM_Score", ascending=False), use_container_width=True, hide_index=True)

    st.subheader("Selected segment recommendations")
    if selected != "All":
        recommendation = view["Marketing_Recommendations"].dropna()
        if not recommendation.empty:
            for key, value in recommendation.iloc[0].items():
                st.write(f"**{key}:** {value}")
