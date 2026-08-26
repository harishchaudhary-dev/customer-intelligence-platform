# Customer Intelligence Platform

> **Production-oriented Customer Segmentation & RFM Analytics Platform built with Python, Streamlit, Pandas, and Scikit-learn.**

A data-driven customer intelligence platform that transforms transactional retail data into actionable customer segments using **RFM (Recency, Frequency, Monetary) analysis**, statistical scoring, and unsupervised machine learning.

The platform is designed with an **AI Engineer / production development mindset**, focusing on data validation, reproducible preprocessing, feature engineering, customer segmentation, business interpretation, and interactive analytics.

---

## 🚀 Overview

Customer Intelligence Platform helps businesses answer questions such as:

* Which customers are most valuable?
* Which customers are becoming inactive?
* Which customers purchase frequently?
* Which customers generate the highest revenue?
* Which customers are at risk of churn?
* How can customers be grouped into meaningful behavioral segments?
* What customer segments should receive targeted campaigns?

The system processes transactional data and converts raw invoice-level records into customer-level intelligence.

### Core Pipeline

```text
Raw Transaction Data
        │
        ▼
Data Validation
        │
        ▼
Data Cleaning & Type Conversion
        │
        ▼
Feature Engineering
        │
        ▼
RFM Aggregation
        │
        ▼
RFM Scoring
        │
        ▼
Customer Segmentation
        │
        ▼
Business Intelligence
        │
        ▼
Interactive Streamlit Dashboard
```

---

# ✨ Key Features

## 1. Transaction Data Upload

Supports CSV-based transactional datasets containing fields such as:

```text
Country
CustomerID
Description
InvoiceDate
InvoiceNo
Quantity
StockCode
UnitPrice
```

The application validates required columns before processing the dataset.

---

## 2. Data Validation

The ingestion layer validates:

* Required columns
* Missing values
* Invalid dates
* Invalid numeric values
* Duplicate transactions
* Negative quantities
* Invalid prices
* Customer identifiers

Example validation:

```python
required_columns = {
    "Country",
    "CustomerID",
    "Description",
    "InvoiceDate",
    "InvoiceNo",
    "Quantity",
    "StockCode",
    "UnitPrice",
}

missing_columns = required_columns - set(df.columns)

if missing_columns:
    raise ValueError(
        f"Missing required columns: {', '.join(sorted(missing_columns))}"
    )
```

This prevents downstream analytics from failing because of malformed input data.

---

# 📊 RFM Analytics

The platform calculates three fundamental customer behavior metrics.

## Recency

Measures how recently a customer made a purchase.

```text
Recency = Reference Date - Last Purchase Date
```

Lower values indicate more recent activity.

---

## Frequency

Measures how frequently a customer purchases.

```text
Frequency = Number of Unique Invoices
```

Higher frequency generally indicates stronger customer engagement.

---

## Monetary

Measures the total customer revenue contribution.

```text
Monetary = Σ(Quantity × UnitPrice)
```

Higher monetary value indicates greater customer revenue contribution.

---

# 🧠 RFM Scoring

Customers are scored independently across:

```text
Recency
Frequency
Monetary
```

The implementation uses business-weighted RFM scoring:

```text
Recency    → 15%
Frequency  → 28%
Monetary   → 57%
```

The scoring pipeline converts raw behavioral metrics into normalized customer intelligence that can be used for segmentation and prioritization.

---

# 🤖 Customer Segmentation

The platform supports configurable customer clustering.

Users can select the number of clusters from the dashboard.

Example:

```text
Number of Clusters
2 ───────●────── 8
```

The segmentation layer uses unsupervised machine learning to identify customers with similar purchasing behavior.

Typical segments may include:

```text
High-Value Customers
Loyal Customers
Potential Loyalists
At-Risk Customers
Inactive Customers
Low-Value Customers
```

The exact segment interpretation depends on the generated cluster characteristics.

---

# 🔄 Returns & Refund Handling

Retail datasets commonly contain negative quantities representing refunds or returned products.

The application provides a configurable option:

```text
Include returns/refunds in RFM
```

This allows analysts to evaluate customer behavior under different business assumptions.

---

# 💰 Revenue Engineering

Revenue is derived from transaction-level information:

```python
df["Revenue"] = df["Quantity"] * df["UnitPrice"]
```

This enables customer-level monetary analysis and revenue-based segmentation.

---

# 📈 Dashboard

The Streamlit interface provides an interactive analytics experience for exploring customer intelligence.

Typical dashboard capabilities include:

* Dataset upload
* Dataset validation
* Transaction statistics
* Customer metrics
* RFM analysis
* Customer segmentation
* Cluster exploration
* Revenue analysis
* Customer distribution
* Interactive charts
* Configurable clustering
* Returns/refund analysis

---

# 🏗️ Architecture

```text
                     ┌─────────────────────┐
                     │   Transaction CSV   │
                     └──────────┬──────────┘
                                │
                                ▼
                     ┌─────────────────────┐
                     │   Data Validation   │
                     └──────────┬──────────┘
                                │
                                ▼
                     ┌─────────────────────┐
                     │ Data Preprocessing  │
                     └──────────┬──────────┘
                                │
                                ▼
                     ┌─────────────────────┐
                     │ Feature Engineering │
                     └──────────┬──────────┘
                                │
                                ▼
                     ┌─────────────────────┐
                     │    RFM Analysis     │
                     └──────────┬──────────┘
                                │
                                ▼
                     ┌─────────────────────┐
                     │   RFM Scoring       │
                     └──────────┬──────────┘
                                │
                                ▼
                     ┌─────────────────────┐
                     │ ML Clustering       │
                     └──────────┬──────────┘
                                │
                                ▼
                     ┌─────────────────────┐
                     │ Streamlit Dashboard │
                     └─────────────────────┘
```

---

# 🛠️ Technology Stack

| Category            | Technology   |
| ------------------- | ------------ |
| Language            | Python       |
| UI / Dashboard      | Streamlit    |
| Data Processing     | Pandas       |
| Numerical Computing | NumPy        |
| Machine Learning    | Scikit-learn |
| Visualization       | Plotly       |
| Data Format         | CSV          |
| Version Control     | Git          |
| Repository          | GitHub       |

---

# 📁 Project Structure

```text
customer-intelligence-platform/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── online_retail_test.csv
│
├── src/
│   ├── __init__.py
│   ├── preprocessing.py
│   ├── rfm.py
│   └── clustering.py
│
└── assets/
    └── screenshots/
```

If your current implementation is contained in a single `app.py`, the architecture can later be refactored into the `src/` modules above as the project grows.

---

# ⚙️ Installation

## 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/customer-intelligence-platform.git
cd customer-intelligence-platform
```

## 2. Create a virtual environment

### Windows

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

# 📦 Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

# ▶️ Run the Application

Use:

```bash
python -m streamlit run app.py
```

The application will normally become available at:

```text
http://localhost:8501
```

Using `python -m streamlit` is recommended when the Streamlit executable is not available directly in the system PATH.

---

# 📄 Dataset Requirements

The uploaded CSV must contain these columns:

```text
Country
CustomerID
Description
InvoiceDate
InvoiceNo
Quantity
StockCode
UnitPrice
```

Example:

```csv
Country,CustomerID,Description,InvoiceDate,InvoiceNo,Quantity,StockCode,UnitPrice
United Kingdom,17850,WHITE HANGING HEART T-LIGHT HOLDER,2026-08-01 08:26,536365,6,85123A,2.55
France,12583,RED WOOLLY HOTTIE WHITE HEART,2026-08-02 09:15,536367,6,84029E,3.39
Germany,12431,SET OF 3 CAKE TINS PANTRY DESIGN,2026-08-02 10:30,536368,4,22960,4.25
```

---

# 🧹 Data Processing

The application converts incoming data into appropriate analytical types.

```python
df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"],
    errors="coerce"
)

df["CustomerID"] = pd.to_numeric(
    df["CustomerID"],
    errors="coerce"
)

df["Quantity"] = pd.to_numeric(
    df["Quantity"],
    errors="coerce"
)

df["UnitPrice"] = pd.to_numeric(
    df["UnitPrice"],
    errors="coerce"
)
```

Revenue is then calculated:

```python
df["Revenue"] = (
    df["Quantity"] *
    df["UnitPrice"]
)
```

This type normalization is important because CSV files commonly load dates and numeric fields as strings.

---

# 🧪 Error Handling

The application handles common dataset problems including:

```text
Missing required columns
Invalid InvoiceDate values
Invalid CustomerID values
Invalid Quantity values
Invalid UnitPrice values
Missing customer records
Malformed CSV files
Empty datasets
Invalid transaction records
```

Example:

```text
Unable to process the dataset:
Missing required columns:
Country, CustomerID, InvoiceDate
```

---

# 🔬 Machine Learning Approach

Customer segmentation is treated as an unsupervised learning problem.

The general workflow is:

```text
Customer Transactions
        ↓
Customer Aggregation
        ↓
RFM Features
        ↓
Feature Transformation
        ↓
Clustering
        ↓
Cluster Profiles
        ↓
Business Interpretation
```

The goal is not simply to generate clusters, but to translate those clusters into meaningful customer behavior.

---

# 📌 Example Business Insights

The platform can help identify customers such as:

### High-Value Customers

Characteristics:

```text
Low Recency
High Frequency
High Monetary Value
```

Business action:

```text
VIP programs
Premium offers
Early product access
Personalized campaigns
```

### At-Risk Customers

Characteristics:

```text
High Recency
Previously high Frequency
Previously high Monetary Value
```

Business action:

```text
Win-back campaigns
Personalized discounts
Retention offers
```

### Low-Engagement Customers

Characteristics:

```text
High Recency
Low Frequency
Low Monetary Value
```

Business action:

```text
Reactivation campaigns
Low-cost marketing
Targeted promotions
```

---

# 🧠 AI Engineer Design Principles

This project follows several production-oriented principles:

* Explicit data contracts
* Input validation
* Defensive data preprocessing
* Deterministic feature engineering
* Separation of business logic
* Configurable ML parameters
* Explainable customer segmentation
* Reproducible analytics
* Graceful error handling
* Modular architecture
* Clear dependency management
* Git-based version control

---

# 🚧 Production Improvements

For a production deployment, the architecture can be extended with:

### Backend

```text
FastAPI
PostgreSQL
Redis
Celery
```

### Data Engineering

```text
Apache Airflow
Kafka
Spark
AWS S3
```

### Machine Learning

```text
MLflow
Feature Store
Model Registry
Automated Model Evaluation
```

### Infrastructure

```text
Docker
GitHub Actions
AWS / Azure / GCP
Kubernetes
```

### Observability

```text
Structured Logging
Prometheus
Grafana
Application Monitoring
Data Quality Monitoring
```

---

# 🔐 Security Considerations

Never commit:

```text
.env
API keys
Database passwords
Access tokens
Private customer data
Production datasets
Cloud credentials
```

Use environment variables or a secure secret manager for sensitive configuration.

---

# 🧪 Testing Strategy

Recommended testing layers:

```text
Unit Tests
    ↓
Data Validation Tests
    ↓
Feature Engineering Tests
    ↓
RFM Calculation Tests
    ↓
ML Pipeline Tests
    ↓
Integration Tests
    ↓
UI Validation
```

Example test cases:

```text
✓ Valid CSV
✓ Missing column
✓ Empty CSV
✓ Invalid date
✓ Invalid numeric value
✓ Negative quantity
✓ Duplicate invoice
✓ Refund transaction
✓ Single customer
✓ Multiple customer segments
```

---

# 📊 Performance Considerations

For large datasets:

* Avoid unnecessary DataFrame copies
* Prefer vectorized Pandas operations
* Reduce memory-heavy intermediate objects
* Use categorical dtypes where appropriate
* Cache expensive transformations
* Aggregate transactions before ML processing
* Consider Parquet for large datasets
* Move heavy processing to an asynchronous backend when required

For enterprise-scale datasets, the processing layer can be migrated from Pandas to Spark or a distributed data-processing architecture.

---

# 🗺️ Roadmap

## Phase 1 — Analytics

* [x] CSV upload
* [x] Data validation
* [x] RFM calculation
* [x] RFM scoring
* [x] Customer clustering
* [x] Interactive dashboard

## Phase 2 — Intelligence

* [ ] Automated segment naming
* [ ] Customer lifetime value
* [ ] Churn prediction
* [ ] Recommendation engine
* [ ] Customer propensity scoring

## Phase 3 — Production

* [ ] FastAPI backend
* [ ] PostgreSQL
* [ ] Authentication
* [ ] Role-based access control
* [ ] Background processing
* [ ] Docker deployment
* [ ] CI/CD pipeline
* [ ] MLflow integration

## Phase 4 — Enterprise AI

* [ ] Real-time customer scoring
* [ ] Event streaming
* [ ] Feature store
* [ ] Automated model retraining
* [ ] AI-powered customer insights
* [ ] Natural-language analytics assistant

---

# 💼 Business Value

The platform converts raw transactional data into actionable customer intelligence.

Instead of asking:

> "What happened in our sales data?"

business teams can ask:

> "Which customers should we retain, reward, reactivate, or target next?"

This enables data-driven:

* Customer retention
* Marketing personalization
* Revenue optimization
* Customer prioritization
* Loyalty programs
* Campaign targeting
* Churn reduction

---

# 📸 Screenshots

Add application screenshots here:

```text
assets/screenshots/dashboard.png
assets/screenshots/rfm-analysis.png
assets/screenshots/customer-segments.png
```

Example Markdown:

```markdown
![Dashboard](assets/screenshots/dashboard.png)
```

---

# 🚀 Deployment

The application can be deployed using:

```text
Streamlit Community Cloud
Docker
AWS
Azure
Google Cloud
```

For production environments, containerization and a dedicated backend/data layer are recommended instead of relying entirely on Streamlit.

---

# 🤝 Contributing

Contributions are welcome.

Recommended workflow:

```bash
git checkout -b feature/customer-churn
```

Make your changes, test them, and commit:

```bash
git add .
git commit -m "feat: add customer churn analysis"
```

Push the branch:

```bash
git push origin feature/customer-churn
```

Then open a Pull Request.

---

# 📜 License

This project is intended for educational, portfolio, and analytical purposes.

Add an appropriate open-source license before distributing the project publicly.

---

# 👨‍💻 Author

**Harishchandra Chaudhary**

AI Engineer | Python | Machine Learning | Generative AI | FastAPI | React

Focused on building production-oriented AI and data applications.

---

# ⭐ Project Highlights

```text
Python
        +
Pandas
        +
Machine Learning
        +
RFM Analytics
        +
Customer Segmentation
        +
Streamlit
        =
Customer Intelligence Platform
```

If this project helped you understand customer analytics or machine learning workflows, consider giving the repository a ⭐.
