from __future__ import annotations

import pandas as pd

from .rfm import cluster_summary


def build_analytics(df: pd.DataFrame, rfm: pd.DataFrame) -> dict:
    returns = df.loc[df["Quantity"] < 0].copy()
    positive = df.loc[df["Quantity"] > 0].copy()

    total_revenue = float(df["TotalPrice"].sum())
    positive_revenue = float(positive["TotalPrice"].sum())
    return_rate = (len(returns) / len(df) * 100) if len(df) else 0.0

    product_sales = (
        positive.groupby("Description", as_index=False)
        .agg(Units=("Quantity", "sum"), Revenue=("TotalPrice", "sum"))
        .sort_values("Revenue", ascending=False)
    )
    country_sales = (
        df.groupby("Country", as_index=False)
        .agg(Orders=("InvoiceNo", "nunique"), Revenue=("TotalPrice", "sum"), Avg_Order_Value=("TotalPrice", "mean"))
        .sort_values("Orders", ascending=False)
    )
    monthly = (
        df.groupby("YearMonth", as_index=False)
        .agg(Orders=("InvoiceNo", "nunique"), Revenue=("TotalPrice", "sum"))
        .sort_values("YearMonth")
    )
    hourly = df.groupby("OrderHour", as_index=False).agg(Orders=("InvoiceNo", "nunique"))
    daily = df.groupby("DayOfWeek", as_index=False).agg(Orders=("InvoiceNo", "nunique"))

    segment = (
        rfm.groupby("Customer_segment", as_index=False)
        .agg(Customers=("CustomerID", "count"), Revenue=("Monetary", "sum"), Avg_RFM=("RFM_Score", "mean"))
        .sort_values("Customers", ascending=False)
    )
    returns_by_product = (
        returns.groupby("Description", as_index=False)
        .agg(Returned_Units=("Quantity", "sum"), Return_Lines=("InvoiceNo", "count"))
        .assign(Returned_Units=lambda x: x["Returned_Units"].abs())
        .sort_values("Return_Lines", ascending=False)
    )

    # The notebook creates synthetic payment methods. Keep that concept explicit instead of treating it as source truth.
    kpis = {
        "Transactions": len(df),
        "Customers": int(rfm["CustomerID"].nunique()),
        "Orders": int(df["InvoiceNo"].nunique()),
        "Revenue": total_revenue,
        "Positive Revenue": positive_revenue,
        "Return Rate": return_rate,
        "Products": int(df["Description"].nunique()),
        "Countries": int(df["Country"].nunique()),
    }

    return {
        "kpis": kpis,
        "cluster_summary": cluster_summary(rfm),
        "segment_summary": segment,
        "product_sales": product_sales,
        "country_sales": country_sales,
        "monthly": monthly,
        "hourly": hourly,
        "daily": daily,
        "returns_by_product": returns_by_product,
        "data_quality": {
            "raw_rows": int(df.attrs.get("rows_before_cleaning", len(df))),
            "clean_rows": len(df),
            "duplicate_rows_removed": int(max(0, df.attrs.get("rows_before_cleaning", len(df)) - len(df))),
            "missing_values": df.isna().sum().sort_values(ascending=False).to_dict(),
            "date_start": df["InvoiceDate"].min(),
            "date_end": df["InvoiceDate"].max(),
        },
    }
