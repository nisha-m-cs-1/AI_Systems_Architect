import json
import random
with open ("database.json","r")as file:
    database=json.load(file)
sample=random.choice(database)
print("--------Random Audit Sample------------")
print("Claim: ",sample["claim"])
print("Word Count: ",sample["word_count"])