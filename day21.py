import json
with open("audit_log.json","r")as file:
    data=json.load(file)
    print("Loaded Record: ",data)
    print("Saved Claim: ",data["Claim"])
    print("Verification Status: ",data["Status"])
