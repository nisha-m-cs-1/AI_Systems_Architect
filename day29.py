import datetime
import json

def evaluate_claim(claim, reference):
    claim_words = set(claim.lower().split())
    ref_words = set(reference.lower().split())

    if len(claim_words) == 0:
        return 0.0, "Empty Claim"

    score = round((len(claim_words & ref_words) / len(claim_words)) * 100, 1)

    if score >= 75.0:
        status = "Auto-Approved"
    elif score >= 40.0:
        status = "Human Review"
    else:
        status = "Rejected"

    return score, status

claim_text = input("Enter AI claim: ").strip()
ref_text = input("Enter reference evidence: ").strip()

final_score, final_status = evaluate_claim(claim_text, ref_text)
timestamp = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

record = {
    "timestamp": timestamp,
    "claim": claim_text,
    "score": final_score,
    "status": final_status
}

try:
    with open("verified_claims.json", "r") as file:
        history = json.load(file)
except FileNotFoundError:
    history = []

history.append(record)

with open("verified_claims.json", "w") as file:
    json.dump(history, file, indent=4)

print("Decision:", final_status, "| Score:", final_score, "%")
print("Total Verified Claims Stored:", len(history))
