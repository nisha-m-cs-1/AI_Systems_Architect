import json
with open("database.json","r")as file:
    database=json.load(file)
keyword=input("Enter your keyword to search: ").strip().lower()
found=False
for record in database:
    if keyword in record["claim"].lower():
        print("Found:",record["claim"])
        found=True
    if not found:
        print("No matching record found!")
