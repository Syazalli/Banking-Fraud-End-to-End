import sys
import os
from config import BF_settings
from pyspark.sql import functions as F 

def Bronze_layer(spark,CUSTOMER_RAW_DATA_PATH, TRANSACTION_RAW_DATA_PATH, config):
    BF_settings.log.info("=" * 60)
    BF_settings.log.info("Dropping all existing Bronze/Silver/Gold tables...")

    # List of tables to drop
    tables_to_drop = [config["BRONZE_CUST"],config["BRONZE_TXN"],config["SILVER_TXN"],config["GOLD_FRAUD_SUMMARY"],config["GOLD_INVESTIGATION"]]

    # Drop tables
    for table in tables_to_drop:
        try:
            spark.sql(f"DROP TABLE IF EXISTS {table}")
            BF_settings.log.info(f"Successfully dropped table: {table}")

        except Exception as e:
            BF_settings.log.error(f"Failed to drop table {table}: {e}")
            raise

    BF_settings.log.info("Table cleanup completed successfully.")

    BF_settings.log.info("=" * 60)
    BF_settings.log.info(f"Starting Bronze Layer...")

    df_bronze_cust= spark.read.option("multiLine", "true").json(config["CUSTOMER_RAW_DATA_PATH"])

    df_bronze_customer = df_bronze_cust.withColumn("ingestion_timestamp",F.current_timestamp())

    df_bronze_customer.write.mode("overwrite").saveAsTable(config["BRONZE_CUST"])

    BF_settings.log.info(f"Bronze ingestion completed. table = {config["BRONZE_CUST"]}. {df_bronze_customer.count()} rows loaded.")

    df_bronze_trans = spark.read.option("header","true").option("inferSchema","true").csv(config["TRANSACTION_RAW_DATA_PATH"])
    df_bronze_transaction = df_bronze_trans.withColumn("ingestion_timestamp",F.current_timestamp())
    df_bronze_transaction.write.mode("overwrite").saveAsTable(config["BRONZE_TXN"])

    BF_settings.log.info(f"Bronze ingestion completed. table = {config["BRONZE_TXN"]}. {df_bronze_transaction.count()} rows loaded.")
    BF_settings.log.info(f"Bronze Layer Completed...")

    return df_bronze_customer, df_bronze_transaction