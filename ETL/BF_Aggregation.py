import sys
import os
from config import BF_settings
from pyspark.sql import functions as F
from pyspark.sql.types import DoubleType,IntegerType,BooleanType

#Gold Table 1
def gold_fraud_summary(spark,df_silver_final,config):
    BF_settings.log.info("=" * 60)
    BF_settings.log.info(f"Starting Gold Layer...")
    BF_settings.log.info(f"Starting Table = {config["GOLD_FRAUD_SUMMARY"]}")
    df_gold_base = df_silver_final.filter((F.col("status") == "Completed") & (
                                                (F.col("amount") > 2000) |
                                                (F.col("merchant_category").isin("Crypto","Gambling"))) &
                                                (F.col("amount").isNotNull()))
    
    df_gold_fraud_summary = df_gold_base.filter(F.col("amount").isNotNull())\
        .groupBy(F.col("tier"))\
            .agg(F.sum("amount").alias("total_suspicious_amount"),F.count("txn_id").alias("suspicious_txn_count"))

    df_gold_fraud_summary.write.mode("overwrite").saveAsTable(f"{config["GOLD_FRAUD_SUMMARY"]}")

    BF_settings.log.info(f"Gold 1 Layer Completed. table = {config["GOLD_FRAUD_SUMMARY"]}. {df_gold_fraud_summary.count()} rows loaded.")

    BF_settings.log.info(f"Starting Table = {config["GOLD_INVESTIGATION"]}")
    df_gold_investigation = df_gold_base.filter((F.col("status") != "Completed") & ((F.col("amount") > 5000) | (F.col("merchant_category") == "Crypto")))\
        .select(F.col("txn_id"),F.col("name"),F.col("tier"),F.col("amount"),F.col("merchant_category"),F.col("status"))

    df_gold_investigation.write.mode("overwrite").saveAsTable(f"{config["GOLD_INVESTIGATION"]}")

    BF_settings.log.info(f"Gold 2 Layer Completed. table = {config["GOLD_INVESTIGATION"]}. {df_gold_investigation.count()} rows loaded.")

    return df_gold_fraud_summary, df_gold_investigation

