import json
with open("database.json","r")as file:
    database=json.load(file)
keyword=input("Enter your keyword to search: ").strip().lower()
matches=[record["claim"] for record in database if keyword in record["claim"].lower()]
if len(matches)==0:
    print("No matches found!")
else:
    print("Matched claim: ",matches)
    print("Total claim: ",len(matches))