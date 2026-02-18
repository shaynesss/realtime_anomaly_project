import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# transaction and user id, amount, postcode, timestamp, is_anamoly

def generate_transactions(num_users, num_transactions, anomaly_rate):
    transactions = []
    
    user_ids = [f"user_{i:03d}" for i in range(num_users)]
    uk_postcodes = ["SW1A 1AA", "M1 1AE", "B1 1AA", "EH1 1AA", "G1 1AA", "L1 1AA", "LS1 1AA", "NE1 1AA"]
    
    for i in range(num_transactions): 
        transaction_id = f"txn_{i:05d}"
        user_id = random.choice(user_ids)
        amount = random.randint(5, 5000)
        postcode = random.choice(uk_postcodes)
         
        start_date = datetime(2026, 1, 1)  
        random_days = random.randint(0, 30)  
        random_hours = random.randint(0, 23)    
        timestamp = start_date + timedelta(days = random_days, hours = random_hours)
        
        is_anomaly = 0
        
        transaction = {
            "transaction_id": transaction_id,
            "user_id": user_id,
            "amount": amount,
            "postcode": postcode,
            "timestamp": timestamp,
            "is_anomaly": is_anomaly
        }
        transactions.append(transaction)
    
    # Modify transactions

    num_anomalies = int(num_transactions * anomaly_rate)
    anomaly_indices = random.sample(range(num_transactions), num_anomalies)

    third = num_anomalies // 3
    location_indices = anomaly_indices[:third]
    amount_indices = anomaly_indices[third:2*third]
    frequency_indices = anomaly_indices[2*third:]

    for pos in location_indices:
        original = transactions[pos]
        diff_postcode = random.choice([pc for pc in uk_postcodes if pc != original["postcode"]])
    
        time_gap = timedelta(minutes = random.randint(10, 30))
    
        new_transaction = {
            "transaction_id": f"txn_loc_{pos}",
            "user_id": original["user_id"],
            "amount": random.randint(5, 500),
            "postcode": diff_postcode,
            "timestamp": original["timestamp"] + time_gap,
            "is_anomaly": 1
        }
    
        transactions.append(new_transaction)
        transactions[pos]["is_anomaly"] = 1
    
    for pos in amount_indices:
        transactions[pos]["amount"] = max(transactions[pos]["amount"] * 10, 10000)
        transactions[pos]["is_anomaly"] = 1

    for pos in frequency_indices:
        original = transactions[pos]
    
    # Create 4-8 rapid transactions
        num_rapid = random.randint(4, 8)
    
        for i in range(num_rapid):
            time_offset = timedelta(minutes = random.randint(0, 30))
        
            rapid_transaction = {
                "transaction_id": f"txn_freq_{pos}_{i}",
                "user_id": original["user_id"],  
                "amount": random.randint(5, 500),
                "postcode": original["postcode"],  
                "timestamp": original["timestamp"] + time_offset,  
                "is_anomaly": 1
            }
            transactions.append(rapid_transaction)
            transactions[pos]["is_anomaly"] = 1

    df = pd.DataFrame(transactions)
    df.to_csv('data/raw/transactions.csv', index=False)

    return transactions
    
if __name__ == "__main__":
    data = generate_transactions(num_users = 100, num_transactions = 1000, anomaly_rate = 0.05)
    print(f"Generated {len(data)} transactions")
    print("First 5 transaction:", data[:5])

print(f"Anomalies: {sum(1 for t in data if t['is_anomaly'] == 1)}")


# source ./venv/bin/activate
