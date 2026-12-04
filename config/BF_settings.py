import os
from logging import Formatter, StreamHandler, getLogger, INFO
import time

# Setting up Basic Logging
class UTCFormatter(Formatter):
    converter = time.gmtime  # Forces UTC

    def formatTime(self, record, datefmt=None):
        ct = self.converter(record.created)
        if datefmt:
            return time.strftime(datefmt, ct)
        return time.strftime("%Y-%m-%d %H:%M:%S", ct) + f".{int(record.msecs):03d} UTC"

# Create handler
handler = StreamHandler()
handler.setFormatter(UTCFormatter(
    fmt="%(asctime)s | %(levelname)s | %(message)s"
))

# Get your logger and attach the new handler
log = getLogger("PipelineLogger")
log.setLevel(INFO)
log.handlers = [handler]  # Overrides default and prevents duplicate logs on re-run
log.propagate = False


def get_config(USER_EMAIL):

    # Identify project base path
    BASE_PATH = f"/Workspace/Users/{USER_EMAIL}/Banking-Fraud-End-to-End"

    log.info(f"Checking for missing folders in {BASE_PATH}")

    # Required folders validation
    required_folders = [
        "ETL",
        "config",
        "sourcedata",
        "dataquality"
    ]

    missing_folders = []

    for folder in required_folders:
        full_path = f"{BASE_PATH}/{folder}"

        if not os.path.exists(full_path):
            missing_folders.append(folder)

    # Validate required folders
    if missing_folders:
        raise ValueError(
            f"VALIDATION FAILED: The following folders are missing: {missing_folders}"
        )

    log.info("All required folders are present.")

    # Raw data file paths
    CUSTOMER_RAW_DATA_PATH = f"{BASE_PATH}/sourcedata/customers_raw.json"
    TRANSACTION_RAW_DATA_PATH = f"{BASE_PATH}/sourcedata/transactions_raw.csv"

    # Define Bronze/Silver/Gold Table Names
    BRONZE_CUST = "default.bronze_customers"
    BRONZE_TXN = "default.bronze_transactions"
    SILVER_TXN = "default.silver_transactions"
    GOLD_FRAUD_SUMMARY = "default.gold_fraud_summary"
    GOLD_INVESTIGATION = "default.gold_investigation_queue"

    log.info("Settings configured successfully. Ready to ingest data.")

    # Return configuration
    return {
        "BASE_PATH": BASE_PATH,
        "CUSTOMER_RAW_DATA_PATH": CUSTOMER_RAW_DATA_PATH,
        "TRANSACTION_RAW_DATA_PATH": TRANSACTION_RAW_DATA_PATH,
        "BRONZE_CUST": BRONZE_CUST,
        "BRONZE_TXN": BRONZE_TXN,
        "SILVER_TXN": SILVER_TXN,
        "GOLD_FRAUD_SUMMARY": GOLD_FRAUD_SUMMARY,
        "GOLD_INVESTIGATION": GOLD_INVESTIGATION
    }