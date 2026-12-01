claim=input("Enter the research topic: ").strip()
ref= input("Enter your reference for the topic: ").strip()
claim_1=set(claim.lower().split())
ref_1=set(ref.lower().split())
match=claim_1&ref_1
count_1=len(claim_1)
count_2=len(ref_1)
count_4=len(match)
score=(count_4/count_1)*100
verification={"claim":claim,
              "words":count_1,
              "Match":count_4,
              "score":round(score,1)}
print("---------------------------------------------------------------------")
if(score>=75.0):
    verification["status"]="Auto-Approved"
elif(score>=40.0):
    verification["status"]="Human Review"
else:
    verification["status"]="Rjected"

print("----------------------------------------")
for key, value in verification.items():
    print(key, "-->", value)