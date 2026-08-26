from __future__ import annotations

from io import BytesIO
from pathlib import Path

import pandas as pd

REQUIRED_COLUMNS = {
    "InvoiceNo", "StockCode", "Description", "Quantity",
    "InvoiceDate", "UnitPrice", "CustomerID", "Country"
}


def load_transactions(file_bytes: bytes, file_name: str) -> pd.DataFrame:
    suffix = Path(file_name).suffix.lower()
    if suffix != ".csv":
        raise ValueError("Only CSV transaction files are supported in this version.")
    return pd.read_csv(BytesIO(file_bytes), encoding="ISO-8859-1")


def validate_columns(df: pd.DataFrame) -> None:
    missing = REQUIRED_COLUMNS.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")


def clean_transactions(df: pd.DataFrame, include_returns: bool = True) -> pd.DataFrame:
    out = df.copy()
    out["InvoiceDate"] = pd.to_datetime(out["InvoiceDate"], errors="coerce")
    out["CustomerID"] = pd.to_numeric(out["CustomerID"], errors="coerce")
    out["Quantity"] = pd.to_numeric(out["Quantity"], errors="coerce")
    out["UnitPrice"] = pd.to_numeric(out["UnitPrice"], errors="coerce")

    before = len(out)
    out = out.dropna(subset=["CustomerID", "Description", "InvoiceDate", "Quantity", "UnitPrice"])
    out = out.drop_duplicates().reset_index(drop=True)

    # Negative quantities represent returns/refunds in the supplied notebook.
    if not include_returns:
        out = out.loc[out["Quantity"] > 0].copy()

    out["TotalPrice"] = out["Quantity"] * out["UnitPrice"]
    out["OrderDay"] = out["InvoiceDate"].dt.date
    out["OrderHour"] = out["InvoiceDate"].dt.hour
    out["DayOfWeek"] = out["InvoiceDate"].dt.dayofweek
    out["YearMonth"] = out["InvoiceDate"].dt.to_period("M").astype(str)
    out.attrs["rows_before_cleaning"] = before
    out.attrs["rows_after_cleaning"] = len(out)
    return out
