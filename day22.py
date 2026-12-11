import json
database = []
while True:
    claim=input("Enter your claim (or exit): ").strip()
    if claim.lower()=="exit":
        break
    record = {"claim": claim, "word_count": len(claim.split())}
    database.append(record)

with open("database.json", "w") as file:
    json.dump(database, file, indent=4)
print("Saved", len(database), "records to database.json!")
