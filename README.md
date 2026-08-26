# Customer Intelligence Platform — Streamlit

This project refactors the supplied `Customer_RFM.ipynb` into a maintainable Streamlit application with a clear presentation layer and service/analytics layer.

## What is implemented

- CSV upload with schema validation
- Data cleaning and duplicate removal
- RFM calculation: Recency, Frequency, Monetary
- Rank-normalized RFM scoring with the notebook's 15% / 28% / 57% weighting
- KMeans customer clustering with configurable cluster count
- Customer segments and marketing recommendations
- Executive KPI dashboard
- Customer search/filtering
- Product and country analytics
- Return/refund analysis
- Time-of-day, weekday and monthly trends
- CSV exports for cleaned transactions and RFM results
- Cached processing for repeat UI interactions

## Important fixes from the notebook

1. `M_rank_norm` incorrectly uses `F_rank`; it now uses the monetary rank.
2. The notebook creates two different KMeans models (scaled and unscaled); this version uses one consistent standardized model.
3. Marketing recommendations are based on customer segment, not cluster ID, because cluster labels are arbitrary.
4. Average transaction value is calculated as monetary value / number of orders, which is more stable than monetary / quantity.
5. Random payment methods are not treated as real source data.
6. Returns can be included/excluded explicitly from RFM processing.

## Expected input

The CSV should contain these columns:

`InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country`

The original notebook reports 541,909 raw rows, 24.93% missing CustomerID, 0.27% missing Description, 5,225 duplicate rows, and 401,604 rows after its cleaning sequence. These values are dataset-specific and will vary if a different CSV is uploaded.

## Run locally

```bash
python -m venv .venv

# Windows
.venv\\Scripts\\activate

# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

Open the local Streamlit URL and upload the transaction CSV.

## Architecture

```text
Streamlit UI
   |
   +-- ui/components.py   -> controls, KPI cards, exports
   +-- ui/dashboard.py     -> executive dashboard
   +-- ui/customers.py     -> customer/RFM exploration
   +-- ui/products.py      -> product/country analytics
   +-- ui/quality.py       -> data quality and operational charts
   |
   +-- src/data_pipeline.py -> ingestion + validation + cleaning
   +-- src/rfm.py            -> RFM scoring + KMeans + segmentation
   +-- src/analytics.py      -> reusable analytical aggregates
```

Streamlit is the application/UI layer here; the `src/` modules act as the backend/service layer inside the same Python process. If you later need multiple clients, authentication, scheduled jobs or external integrations, this service layer can be moved behind FastAPI without rewriting the analytics logic.
