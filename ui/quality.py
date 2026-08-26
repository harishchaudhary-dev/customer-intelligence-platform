from __future__ import annotations

import plotly.express as px
import streamlit as st


def render_quality(analytics):
    st.subheader("Data quality & operational analytics")
    q = analytics["data_quality"]
    a, b, c, d = st.columns(4)
    a.metric("Rows after cleaning", f"{q['clean_rows']:,}")
    b.metric("Rows removed", f"{q['raw_rows'] - q['clean_rows']:,}")
    c.metric("Start", str(q["date_start"]).split(" ")[0])
    d.metric("End", str(q["date_end"]).split(" ")[0])

    missing = list(q["missing_values"].items())
    if missing:
        miss_df = __import__("pandas").DataFrame(missing, columns=["Column", "Missing"])
        fig = px.bar(miss_df, x="Column", y="Missing", title="Missing values after cleaning")
        st.plotly_chart(fig, use_container_width=True)

    left, right = st.columns(2)
    with left:
        daily = analytics["daily"].copy()
        names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        daily["Day"] = daily["DayOfWeek"].map(dict(enumerate(names)))
        fig = px.bar(daily, x="Day", y="Orders", title="Orders by day of week")
        st.plotly_chart(fig, use_container_width=True)
    with right:
        hourly = analytics["hourly"]
        fig = px.line(hourly, x="OrderHour", y="Orders", markers=True, title="Orders by hour")
        st.plotly_chart(fig, use_container_width=True)

    st.info("The original notebook generates payment methods randomly. Those values are synthetic and should not be presented as real transaction facts.")
