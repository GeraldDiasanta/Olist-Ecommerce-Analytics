# Olist E-Commerce End-to-End Analytics & Forecasting Platform

A production-grade data engineering, predictive modeling, and business intelligence solution utilizing the Olist Brazilian e-commerce dataset. This platform implements a robust star-schema data warehouse, provisions an automated cloud data pipeline, deploys a machine learning time-series forecasting engine, and presents interactive diagnostic dashboards designed for executive-level operational strategy.

---

## 🏗️ Architecture & Data Pipeline Workflow

```text
+------------------+      +-------------------------+      +----------------------+
|  Raw Data (.csv) | ---> | EDA, Cleaning & Schema  | ---> | Predictive Modeling  |
|  Olist Core Data |      | (01_eda_&_cleaning.ipynb)      | (02_prophet_model)   |
+------------------+      +-------------------------+      +----------------------+
                                                                       |
+------------------+      +-------------------------+                  |
| Interactive BI   | <--- | Supabase Cloud Database | <----------------+
| (Power BI Dash)  |      | (postgres_upload.py)    |
+------------------+      +-------------------------+
```

1. **Extraction & Transformation (ELT):** Raw relational data tables are ingested from local storage directory paths, audited for structural anomalies, and reorganized into an optimized star schema.
2. **Feature Engineering:** Calculated markers for logistics fulfillment latency and localized spatial text adjustments are performed during the pre-processing phase.
3. **Machine Learning Forecasting:** Cleaned transactional records pass into a statistical forecasting engine to project long-term revenue trajectories.
4. **Cloud Migration Storage:** Datasets are systematically mapped to a cloud-hosted infrastructure via an optimized relational engine utilizing stream-chunked batch logic.
5. **Visual Discovery Engine:** The cloud instance serves as the live data source for a dual-page analytical suite tracking commercial health and logistics diagnostics.

---

## 🛠️ Technology Stack
* **Data Ingestion & Cleaning:** Python (Pandas, NumPy), Jupyter Notebooks, PyCharm.
* **Predictive Modeling:** Python (Meta Prophet). Trains a machine learning time-series engine to forecast 12 weeks of sales trajectories before the data ever hits the dashboard.
* **Database Architecture & Cloud Storage:** Supabase Cloud Database (PostgreSQL). Implements an optimized relational Star Schema container hosting data fields structured with strict primary/foreign keys and time-zone compliant (`timestamptz`) datatypes.
* **Data Pipeline & Integration:** Python (`postgres_upload.py` utilizing SQLAlchemy, Psycopg2, and `python-dotenv`). Dynamically secures cloud database variables locally while orchestrating a pipeline to stream hundreds of thousands of rows smoothly via chunked batch logic (`chunksize=10000`).
* **Visualization:** Power BI (Direct Query, DAX, Custom Aggregations). Connects to live cloud environments to present an interactive executive suite analyzing enterprise KPIs.

---

## 📊 Business Intelligence & Dashboard Insights

The final presentation layout utilizes an interactive user interface split across two primary operational views:

### 1. Executive Overview
Tailored for corporate decision-makers to track enterprise health and macro-commercial growth vectors.
* **Core Business KPIs:** Tracks **$13.59M in Total Revenue**, **99K Total Orders**, an **Average Order Value (AOV) of $137.75**, and projects an expansive **$24.90M in Total Forecasted Sales**.
* **Revenue Trend vs. Predictive Forecast:** A unified temporal area-line chart blending historical transaction values with an optimized forecasting curve to judge long-term market trajectories.
* **Commercial Category Breakdown:** A structured horizontal performance index identifying the top financial revenue drivers, led by **health_beauty ($1.26M)**, **watches_gifts ($1.21M)**, and **bed_bath_table ($1.04M)**.

### 2. Performance Diagnostics
Tailored for operations and supply chain managers to perform root-cause breakdown analysis on fulfillment inefficiencies.
* **Customer Sentiment Index:** A distribution chart mapping transaction volume against qualitative data (**Customer Review Scores**), surfacing a strong consumer volume base with **57K 5-star reviews**, alongside a distinct friction boundary of **11K 1-star complaints**.
* **Fulfillment Logistics Tracker:** A color-coded compliance visual isolating operational pipeline delays. It highlights a system-wide **Late/Delayed Delivery rate of 6.62% (7K orders)** against an **On-Time arrival rate of 93.38% (92K orders)**.
* **Geographical Demand Map:** An integrated spatial layout graphing orders against customer regional codes across Brazil, providing immediate density insights centered on key macroeconomic corridors.

---

## 🛠️ Detailed Pipeline Component Breakdown

### 💻 Phase 1: Exploratory Data Analysis & Star Schema Engineering
Documented comprehensively inside the `notebooks/` directory, the ingestion step performs structural normalization to prepare the transactional tables for warehouse loading:
* **Text Normalization:** Review title fields and empty descriptive text records are systematically handled by populating empty rows with generic placeholder strings (`'No Review Title'`, `'No Review Message'`) to preserve row integrity.
* **Spatial Optimization:** The raw geolocation database is compressed and deduplicated. It groups records by zip code prefixes and calculates the `mean` geographic coordinates for latitude and longitude, eliminating visual redundancies while preserving regional location lookups.
* **Logistics Formatting:** Five distinct data columns recording timestamps are programmatically transformed into true datetime datatypes to enable deep timeline tracking.
* **Feature Engineering:** Operational latency is calculated by determining the differences between estimated delivery limits and actual arrival dates, creating a strict binary flag (`is_delayed`) where values over 0 days are cataloged as `1` (Late) and others as `0` (On-Time).
* **Granularity Control:** Financial transaction values and installment variables are grouped and aggregated by order identifiers prior to joining, eliminating data-bloat and row-duplication issues in the main fact table.

### 📈 Phase 2: Predictive Time-Series Analytics
The machine learning pipeline extracts historical trends to forecast future sales demand:
* **Temporal Grouping:** Financial records are resampled to weekly granularities (`'W'`), and trailing incomplete observations are removed to prevent skewing future forecasts.
* **Algorithm Deployment:** A Meta **Prophet** time-series forecasting model is configured and initialized, leveraging explicit yearly and weekly seasonality parameters.
* **Confidence Tuning:** The model applies a strict **95% interval width (`interval_width=0.95`)** to generate robust boundary regions (`yhat_lower`, `yhat_upper`) for risk management.
* **Schema Assembly:** Prediction arrays are extended **12 periods (weeks)** into the future. The output is restructured into a BI-ready schema, aligning historical metrics directly alongside forecasted rows.

### ☁️ Phase 3: Automated Cloud Migration Engine
The deployment workflow inside `src/postgres_upload.py` implements an enterprise data transmission script:
* **Secure Environment Loading:** Database variables are loaded dynamically using an isolated system environment manager (`python-dotenv`), keeping security credentials hidden from public repositories.
* **Relational Database Link:** Connection parameters are adjusted programmatically to interface directly with a **Supabase PostgreSQL** cloud cluster via an optimized `SQLAlchemy` database engine and `psycopg2` driver.
* **Chunk-Based Uploads:** Data writes are automated across a table dictionary configuration. The engine uses an operational update policy (`if_exists='replace'`) alongside a strict batch limit (**`chunksize=10000`**) to push hundreds of thousands of rows smoothly without triggering server-side timeouts.

---

## 📂 Project Repository Structure

```text
├── dashboard/
│   └── Olist_ECommerce_Performance_Dashboard.pbix  # Final Power BI file featuring live cloud data connections
├── data/                         # Local storage for raw and processed datasets (Git-ignored)
├── image/                        # Directory for project assets and dashboard screenshots
├── notebooks/
│   ├── 01_eda_&_cleaning.ipynb   # Notebook for data ingestion, cleaning, and star-schema compilation
│   └── 02_predictive_modeling.ipynb # Machine learning notebook for Meta Prophet forecasting
├── src/
│   ├── __init__.py               # Core package directory initialization file
│   └── postgres_upload.py        # Automated cloud migration batch script connecting to Supabase
├── .env                          # Secure environment variables (Git-ignored)
├── .gitignore                    # File exclusion configurations
└── README.md                     # Project documentation
```

---

## 🚀 Execution & Replication Guide

### 1. Environment & Database Configuration
* Initialize a scalable PostgreSQL instance on **Supabase**.
* Create a local environment definition file (`.env`) within your root folder and supply your secured cloud connection url:
```env
DATABASE_URL=postgresql://postgres:[YOUR_PASSWORD]@aws-0-us-east-1.pooler.supabase.com:5432/postgres
```

### 2. Run the Data & Forecasting Pipelines
* Execute the preprocessing steps to clean the raw files and generate the processed star-schema tables:
```bash
jupyter notebook notebooks/01_eda_&_cleaning.ipynb
```
* Execute the machine learning model to generate the 12-week predictive analytics data:
```bash
jupyter notebook notebooks/02_predictive_modeling.ipynb
```

### 3. Trigger Cloud Migration Uploads
* Run the production script to automatically stream your processed data tables straight up to your live Supabase cloud database instance:
```bash
python src/postgres_upload.py
```

### 4. Connect to Dashboard Presentation
* Open `Olist_ECommerce_Performance_Dashboard.pbix` from the `dashboard/` folder using Power BI Desktop.
* Select **Data Source Settings**, click **Change Source**, input your active cloud Supabase credentials, and select **Refresh** to populate the interactive visuals with live data.
```