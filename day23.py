import json

with open("database.json", "r") as file:
    database = json.load(file)

keyword = input("Enter keyword to search: ").strip().lower()

print("--- Matching Records ---")
for record in database:
    if keyword in record["claim"].lower():
        print("Found:", record["claim"], "| Words:", record["word_count"])
