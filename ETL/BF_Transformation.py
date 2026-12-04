import sys
import os
from config import BF_settings
from pyspark.sql.types import DoubleType,IntegerType,BooleanType
from pyspark.sql import functions as F

def silver_transactions(spark,df_bronze_customer,df_bronze_transaction,config):
    BF_settings.log.info("=" * 60)
    BF_settings.log.info("Starting Silver Layer...")

    df_silver_raw = df_bronze_transaction.withColumn("amount",F.regexp_replace(F.col("amount"),",","").try_cast(DoubleType()))\
        .withColumn("status",F.initcap(F.col("status")))\
            .withColumn("txn_date",F.try_to_date(F.col("txn_date"),"yyyy-MM-dd"))

    df_silver_join = df_silver_raw.alias("t").join(df_bronze_customer.alias("c"),(F.col("t.cust_id") == F.col("c.cust_id")),"left").select(
        F.col("t.txn_id"),
        F.col("t.cust_id"),
        F.col("t.amount"),
        F.col("t.currency"),
        F.col("t.merchant_category"),
        F.col("t.txn_date"),
        F.col("t.status"),
        F.col("c.name"),
        F.col("c.tier"),
        F.col("c.risk_level"),
        F.col("t.ingestion_timestamp"))

    df_silver_final = df_silver_join.fillna("UNKNOWN", subset = ["name","tier","risk_level"])

    df_silver_final.write.mode("overwrite").saveAsTable(config["SILVER_TXN"])

    BF_settings.log.info(f"Silver Layer Completed. table = {config["SILVER_TXN"]}. {df_silver_final.count()} rows loaded.")

    BF_settings.log.info(f"Silver Layer Completed...")

    return df_silver_final
