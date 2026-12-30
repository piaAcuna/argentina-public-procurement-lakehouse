# argentina-public-procurement-lakehouse
End-to-end Lakehouse architecture analyzing public procurement and corporate registry data using Azure, Databricks, PySpark, and SQL.

# Argentina Public Procurement Lakehouse 🇦🇷

An end-to-end Data Engineering project implementing a **Medallion Architecture (Bronze, Silver, Gold)** to ingest, standardize, and cross-reference public procurement data (tenders, awards, contracts, and budgets) with corporate registry records in Argentina.

## 🎯 Business Problem & Objectives
Public procurement data and corporate registry records often live in siloed portals with inconsistent naming conventions and formatting issues. This pipeline solves entity resolution challenges to answer key analytical questions:
* Which companies and suppliers are awarded the highest volume and value of public contracts?
* What are the average tender-to-award turnaround times across different government agencies?
* How are contracts distributed across industries, regions, and supplier networks?

## 🏗️ Architecture & Tech Stack
* **Data Ingestion:** Python / Azure Data Factory (ADF) / Microsoft Fabric Pipelines
* **Storage & Lakehouse:** Azure Data Lake Storage Gen2 (ADLS) / OneLake & Delta Lake
* **Data Processing & Entity Resolution:** PySpark (Databricks / Fabric)
* **Data Modeling:** Spark SQL (Star Schema in Gold Layer)
* **Data Sources:** Open Data Portal of Argentina (`datos.gob.ar` - COMPR.AR & National Registry of Companies)

### Medallion Layers
1. **Bronze (Raw):** Unmodified CSV/JSON ingestion with metadata timestamps.
2. **Silver (Cleaned & Enriched):** Schema enforcement, CUIT check-digit validation, text normalization, fuzzy matching for company names, and Delta `MERGE` upserts.
3. **Gold (Curated):** Dimensional model (`fact_awards`, `dim_suppliers`, `dim_agencies`, `dim_date`) optimized for BI reporting.

## 📂 Repository Structure
```text
├── adf_pipelines/   # Azure Data Factory / Fabric pipeline JSON definitions
├── docs/            # Architecture diagrams and data dictionaries
├── notebooks/       # PySpark and SQL notebooks for Bronze, Silver, and Gold layers
├── src/             # Modular Python utilities (CUIT validator, normalization helpers)
└── tests/           # Unit tests using pytest
```

## 🚀 Roadmap
- [x] Repository setup and Medallion architecture design
- [x] CUIT validation and entity standardization module (`src/cuit_validator.py`)
- [ ] Automated ingestion pipeline for `datos.gob.ar` datasets (Bronze)
- [ ] PySpark entity resolution and Delta Lake transformations (Silver)
- [ ] Star Schema dimensional modeling (Gold)
- [ ] Power BI analytical dashboard

