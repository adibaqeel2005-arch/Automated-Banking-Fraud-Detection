import hashlib
import json
import datetime

from concurrent.futures import ThreadPoolExecutor
hash = "0b9787972a425091234e7f65cb7c4d775aab1c2dad8b58b361ea36e5c5ad4cf7"
file_name = "banking_policy.json"
transactions = [
    {"acc_id": "ACC-77", "amount": 6000, "time": 10, "dest_code": 101}, # Over limit
    {"acc_id": "ACC-88", "amount": 500, "time": 2, "dest_code": 999},  # Dest not in whitelist
    {"acc_id": "ACC-77", "amount": 100, "time": 20, "dest_code": 202}, # Outside hours
    {"acc_id": "UNKNOWN", "amount": 50, "time": 12, "dest_code": 101}   # Unknown account
]

def check(file_name):
    try:
        with open(file_name, "rb") as file:
            content = file.read()
            result = hashlib.sha256(content).hexdigest()

            return result
    except:
        print(f"not found")

print(check(file_name))
