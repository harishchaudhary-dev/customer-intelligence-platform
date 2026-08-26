from __future__ import annotations

import plotly.express as px
import streamlit as st


def render_products(analytics):
    st.subheader("Product intelligence")
    product = analytics["product_sales"]
    top = product.head(15).sort_values("Revenue")
    fig = px.bar(top, x="Revenue", y="Description", orientation="h", title="Top products by revenue")
    st.plotly_chart(fig, use_container_width=True)

    left, right = st.columns(2)
    with left:
        st.markdown("**Best-selling products by units**")
        st.dataframe(product.sort_values("Units", ascending=False).head(20), use_container_width=True, hide_index=True)
    with right:
        st.markdown("**Products with the most return lines**")
        st.dataframe(analytics["returns_by_product"].head(20), use_container_width=True, hide_index=True)

    st.subheader("Country performance")
    country = analytics["country_sales"].head(20)
    fig = px.bar(country, x="Country", y="Revenue", hover_data=["Orders", "Avg_Order_Value"], title="Revenue by country")
    fig.update_xaxes(tickangle=45)
    st.plotly_chart(fig, use_container_width=True)
