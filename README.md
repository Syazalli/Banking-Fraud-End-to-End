# Banking-Fraud-End-to-End

🏦 The Scenario: Real-Time Banking Fraud Detection
The Business Context:
The Fraud Analytics team needs a robust data pipeline. The upstream core banking system drops a daily CSV of raw card transactions and a JSON file of customer risk profiles.

The Business Problem:
The fraud team needs a Gold-layer dataset to feed their dashboards. 
They want to know which customer segments (Tiers) are experiencing the highest volume of suspicious activity, and they need a clean, reliable list of suspicious transactions for the investigations team.

The Ideal Outcome :
Build an end-to-end Medallion Architecture (Bronze → Silver → Gold) in Databricks. By the end, you will have three Delta tables and a report answering the business question.

How to execute?

Download all the present folders and execute BF_Orchestration.py

All pipelines should be executed sequentially, and the final output will be provided.

