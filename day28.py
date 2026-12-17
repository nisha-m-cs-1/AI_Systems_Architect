import json
with open("database.json","r")as file:
    database=json.load(file)
total_claims=len(database)
total_words=0
for record in database:
    total_words=total_words+record["word_count"]
    average_words=round(total_words/total_claims,2)
print("Total_Claim: ",total_claims)
print("Total_words: ",total_words)
print("Average_words: ",average_words)