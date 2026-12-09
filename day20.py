import datetime
import json
claim=input("Enter your claim: ").strip()
timestamp=datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
record={
    "Timestamp":timestamp,
    "Claim":claim,
    "Status":"Verified"
}
with open("audit_log.json","w") as file:
    json.dump(record,file,indent=4)
print("Saved the JSON data in a file")