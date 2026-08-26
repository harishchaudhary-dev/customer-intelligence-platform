from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

SEGMENT_RULES = [
    (4.5, "Top Customers"),
    (4.0, "High Value Customers"),
    (3.0, "Medium Value Customers"),
    (1.6, "Low Value Customers"),
    (-np.inf, "Lost Customers"),
]

RECOMMENDATIONS = {
    "Top Customers": {
        "Retention": "Focus on loyalty programs, VIP treatment and exclusive offers.",
        "Upsell": "Offer complementary products and premium bundles.",
    },
    "High Value Customers": {
        "Promotions": "Use targeted incentives and related-product offers.",
        "Personalization": "Use purchase history for personalized recommendations.",
    },
    "Medium Value Customers": {
        "Win-Back": "Use targeted campaigns to increase purchase frequency.",
        "Subscription": "Test subscription or replenishment programs.",
    },
    "Low Value Customers": {
        "Education": "Use product education and low-friction offers.",
        "Reactivation": "Run controlled reactivation campaigns.",
    },
    "Lost Customers": {
        "Reactivation": "Test win-back campaigns and suppress unresponsive cohorts.",
        "Research": "Collect feedback before increasing acquisition spend.",
    },
}


def _rank_percentile(series: pd.Series, ascending: bool) -> pd.Series:
    rank = series.rank(method="average", ascending=ascending)
    return (rank / rank.max()) * 100


def assign_segment(score: float) -> str:
    for threshold, label in SEGMENT_RULES:
        if score > threshold:
            return label
    return "Lost Customers"


def build_rfm(df: pd.DataFrame, n_clusters: int = 4, include_returns: bool = True):
    clean = df.copy()
    if not include_returns:
        clean = clean.loc[clean["Quantity"] > 0].copy()

    current_date = clean["InvoiceDate"].max()
    recency = clean.groupby("CustomerID", as_index=False)["InvoiceDate"].max()
    recency["Recency"] = (current_date - recency["InvoiceDate"]).dt.days
    recency = recency[["CustomerID", "Recency"]]

    frequency = (
        clean.groupby("CustomerID", as_index=False)["InvoiceNo"]
        .nunique()
        .rename(columns={"InvoiceNo": "Frequency"})
    )
    monetary = (
        clean.assign(TotalPrice=clean["Quantity"] * clean["UnitPrice"])
        .groupby("CustomerID", as_index=False)["TotalPrice"]
        .sum()
        .rename(columns={"TotalPrice": "Monetary"})
    )
    quantity = (
        clean.groupby("CustomerID", as_index=False)["Quantity"]
        .sum()
        .rename(columns={"Quantity": "Quantity"})
    )

    rfm = recency.merge(frequency, on="CustomerID").merge(monetary, on="CustomerID").merge(quantity, on="CustomerID")

    # The supplied notebook intended percentile/rank-based RFM scoring.
    # Fix: M_rank_norm must be based on monetary rank, not frequency rank.
    rfm["R_rank_norm"] = _rank_percentile(rfm["Recency"], ascending=False)
    rfm["F_rank_norm"] = _rank_percentile(rfm["Frequency"], ascending=True)
    rfm["M_rank_norm"] = _rank_percentile(rfm["Monetary"], ascending=True)

    # Preserve the notebook's business weighting, but keep the score on a 0-5 scale.
    rfm["RFM_Score"] = (
        0.15 * rfm["R_rank_norm"]
        + 0.28 * rfm["F_rank_norm"]
        + 0.57 * rfm["M_rank_norm"]
    ) / 20.0
    rfm["RFM_Score"] = rfm["RFM_Score"].clip(0, 5).round(2)
    rfm["Customer_segment"] = rfm["RFM_Score"].map(assign_segment)
    rfm["Average_Transaction_Value"] = np.where(
        rfm["Frequency"] > 0, rfm["Monetary"] / rfm["Frequency"], 0.0
    )

    features = rfm[["Recency", "Frequency", "Monetary"]].replace([np.inf, -np.inf], np.nan).fillna(0)
    scaler = StandardScaler()
    scaled = scaler.fit_transform(features)

    k = max(2, min(int(n_clusters), len(rfm) - 1))
    model = KMeans(n_clusters=k, init="k-means++", n_init=10, max_iter=300, random_state=42)
    rfm["Cluster"] = model.fit_predict(scaled)

    rfm["Marketing_Recommendations"] = rfm["Customer_segment"].map(RECOMMENDATIONS)
    rfm.attrs["cluster_model"] = model
    rfm.attrs["cluster_scaler"] = scaler
    rfm.attrs["current_date"] = current_date
    return rfm, clean


def cluster_summary(rfm: pd.DataFrame) -> pd.DataFrame:
    summary = (
        rfm.groupby("Cluster", as_index=False)
        .agg(
            Customer_Count=("CustomerID", "count"),
            Avg_Recency=("Recency", "mean"),
            Avg_Frequency=("Frequency", "mean"),
            Avg_Monetary=("Monetary", "mean"),
            Total_Revenue=("Monetary", "sum"),
            Avg_Transaction_Value=("Average_Transaction_Value", "mean"),
        )
        .round(2)
    )
    return summary
