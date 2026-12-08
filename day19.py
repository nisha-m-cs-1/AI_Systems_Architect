import datetime
import json
claim=input("Enter your cliam to log: ").strip()
timestamp=datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
record={
    "Timestamp":timestamp,
    "Claim":claim,
    "Status":"Verified"
    }
print(json.dumps(record,indent=4))