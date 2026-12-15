import json

with open("database.json", "r") as file:
    database = json.load(file)

ranked = sorted(database, key=lambda record: record["word_count"], reverse=True)

print("--- Claims Ranked by Word Count (Highest First) ---")
for record in ranked:
    print(record["word_count"], "words -->", record["claim"])
