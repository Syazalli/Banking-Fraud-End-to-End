import json
import random
from config import BF_settings

def customer_data_load(CUSTOMER_RAW_DATA_PATH):
    BF_settings.log.info("=" * 60)
    BF_settings.log.info("Starting cusomer raw data ingeston...")
    customers = [
        {"cust_id": "C001", "name": "Alice", "tier": "Gold", "risk_level": "Low"},
        {"cust_id": "C002", "name": "Bob", "tier": "Silver", "risk_level": "Medium"},
        {"cust_id": "C003", "name": "Charlie", "tier": "Bronze", "risk_level": "High"},
        {"cust_id": "C004", "name": "Diana", "tier": "Gold", "risk_level": "Low"},
        {"cust_id": "C005", "name": "Eve", "tier": "Silver", "risk_level": "High"},
        {"cust_id": "C006", "name": "Frank", "tier": "Bronze", "risk_level": "Medium"},
        {"cust_id": "C007", "name": "Grace", "tier": "Gold", "risk_level": "Low"},
        {"cust_id": "C008", "name": "Heidi", "tier": "Silver", "risk_level": "Medium"},
        {"cust_id": "C009", "name": "Ivan", "tier": "Bronze", "risk_level": "Low"},
        {"cust_id": "C010", "name": "Judy", "tier": "Gold", "risk_level": "High"}]
    # Customers C011 and C012 are intentionally MISSING from this file (Orphaned transactions)
    with open(CUSTOMER_RAW_DATA_PATH, "w") as f:
        json.dump(customers, f, indent=4)

    BF_settings.log.info(f"Successfully ingested {len(customers)} raw customer records.")
    BF_settings.log.info(f"File location: {CUSTOMER_RAW_DATA_PATH}")

    return customers

def transaction_data_load(TRANSACTION_RAW_DATA_PATH):
    BF_settings.log.info("=" * 60)
    BF_settings.log.info("Starting transaction raw data ingeston...")
    transactions = ["txn_id,cust_id,amount,currency,merchant_category,txn_date,status"]
    merchants = ["Retail", "Travel", "Crypto", "Gambling", "Groceries", "Electronics"]
    currencies = ["SGD", "USD", "EUR"]
    statuses = ["Completed", "completed", "Pending", "Failed"]
    amounts = ["150.00", "1200.00", "N/A", "ERROR", "45.00", "5000.00", "250.50", "12.00"]
    
    for i in range(1, 1089):
        cust_id = f"C{random.randint(1, 12):03d}" # Includes C011 and C012 which don't exist in JSON
        amount = random.choice(amounts)
        currency = random.choice(currencies)
        merchant = random.choice(merchants)
        status = random.choice(statuses)
        date = f"2024-0{random.randint(1, 2)}-{random.randint(1, 28):02d}"

        transactions.append(f"TXN{i:03d},{cust_id},{amount},{currency},{merchant},{date},{status}")
    with open(TRANSACTION_RAW_DATA_PATH, "w") as f:
        f.write("\n".join(transactions))
    
    BF_settings.log.info(f"Successfully ingested {len(transactions)} raw transaction records.")
    BF_settings.log.info(f"File location: {TRANSACTION_RAW_DATA_PATH}")
    BF_settings.log.info(f"Ingestion stage Completed...")

    return transactions