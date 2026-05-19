# Healthcare ETL Pipeline

## Project Overview
This project is an end-to-end **ETL (Extract, Transform, Load) pipeline** built using Python.  
It processes raw healthcare data in JSON format, performs cleaning and validation, stores processed data in CSV format, loads it into a SQLite database, and performs SQL-based analysis.

The goal of this project is to simulate a real-world **data engineering pipeline** used in healthcare analytics systems.

---

## ETL Pipeline Architecture

```
JSON (Raw Data)
      ↓
Ingestion (Load JSON into Pandas)
      ↓
Cleaning (Remove duplicates, handle missing values)
      ↓
Validation (Schema & data quality checks)
      ↓
CSV (Processed Layer)
      ↓
SQLite Database (Final Storage)
      ↓
SQL Analysis (Insights & Reporting)
```

---

## 🛠️ Tech Stack

- Python 🐍
- Pandas
- SQLAlchemy
- SQLite
- SQL
- VS Code

---

## Project Structure

```
healthcare-etl-pipeline/
│
├── data/
│   ├── raw/
│   │   └── healthcare_dataset.json
│   ├── processed/
│   │   └── healthcare_cleaned.csv
│   └── final/
        └── healthcare.db
│
├── Ingestion/
│   └── ingest.py
│
├── Cleaning/
│   └── clean.py
│
├── Transformation/
│   └── transform.py
│
├── Validation/
│   └── valid.py
│
├── Analysis/
│   ├── query.sql
│   └── run_query.py
│
├── config.py
├── main.py
└── requirements.txt
```

---

## Features

- Load raw healthcare JSON data
- Clean data (duplicates, missing values)
- Validate schema and data quality
- Save processed data as CSV
- Load data into SQLite database
- Perform SQL-based analytics
- Modular ETL pipeline design

---

## Sample SQL Insights

- Top 5 most common diseases
- Average billing amount per condition
- Total revenue generated
- Patient distribution by condition

---

## How to Run This Project

### 1. Clone the repository
```bash
git clone https://github.com/your-username/healthcare-etl-pipeline.git
cd healthcare-etl-pipeline
```

---

### 2. Create virtual environment
```bash
python -m venv .venv
source .venv/bin/activate   # Mac/Linux
.venv\Scripts\activate      # Windows
```

---

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

---

### 4. Run the pipeline
```bash
python main.py
```

---

### 5. Run SQL analysis (optional)
```bash
python Analysis/run_query.py
```

---

## What I Learned

- Building ETL pipelines from scratch
- Handling JSON-based raw datasets
- Data cleaning and validation techniques
- Database integration using SQLite
- Writing analytical SQL queries
- Structuring modular Python projects

---

