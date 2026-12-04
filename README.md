# 🏦 End-to-End Banking Fraud Data Pipeline

## 📌 Project Overview
**The Scenario:** The Fraud Analytics team requires a robust data pipeline to process daily raw core banking transactions (CSV) and customer risk profiles (JSON).
**The Problem:** The fraud team needs a reliable, refined dataset to feed their dashboards. They need to identify which customer segments (Tiers) experience the highest volume of suspicious activity and require a clean queue of transactions for investigators.
**The Solution:** An end-to-end Medallion Architecture (Bronze → Silver → Gold) built on Azure Databricks, culminating in three Delta tables and a prioritized fraud investigation queue.

## 🏗️ Architecture & Tech Stack
*   **Platform:** Azure Databricks
*   **Storage:** Delta Lake
*   **Language:** PySpark, Python
*   **Architecture:** Medallion (Bronze / Silver / Gold)
*   **Version Control:** GitHub (Databricks Repos)

### The Medallion Layers:
1.  **🥉 Bronze (Raw):** Ingests raw CSV and JSON data, preserving historical lineage.
2.  **🥈 Silver (Cleansed):** Cleanses data types, handles nulls, and applies complex window functions to calculate customer velocity and anomaly scores.
3.  **🥇 Gold (Aggregated):** 
    *   `gold_fraud_summary`: Aggregated risk metrics by customer tier.
    *   `gold_investigation_queue`: A prioritized list of high-risk transactions for human review.

## 📂 Repository Structure
```text
📦 Banking-Fraud-End-to-End
 ┣ 📂 config/            # Environment configurations and settings
 ┣ 📂 dataquality/       # (Coming soon) Data validation and quality checks
 ┣ 📂 ETL/               # PySpark scripts for Extraction, Transformation, Aggregation
 ┣ 📂 sourcedata/        # Raw ingestion files (JSON/CSV)
 ┣ 📜 BF_Orchestration   # Main entry point notebook (Orchestrates the pipeline)
 ┗ 📜 README.md

