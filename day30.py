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

def load_history():
    try:
        with open("verified_claims.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_history(history):
    with open("verified_claims.json", "w") as file:
        json.dump(history, file, indent=4)

while True:
    print("\n=== AI Claim Verification Gatekeeper (v1.0) ===")
    print("1. Verify & Log New Claim")
    print("2. View Audit Summary")
    print("3. Exit")

    choice = input("Select option (1/2/3): ").strip()

    if choice == "1":
        claim_text = input("Enter AI claim: ").strip()
        ref_text = input("Enter reference evidence: ").strip()
        score, status = evaluate_claim(claim_text, ref_text)
        timestamp = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        history = load_history()
        history.append({
            "timestamp": timestamp,
            "claim": claim_text,
            "score": score,
            "status": status
        })
        save_history(history)
        print("Result:", status, "| Score:", score, "%")

    elif choice == "2":
        history = load_history()
        print("Total Audited Claims:", len(history))
        for item in history:
            print("-", item["claim"], "-->", item["status"], f"({item['score']}%)")

    elif choice == "3":
        print("Shutting down AI Gatekeeper. 30-Day Capstone Complete!")
        break

    else:
        print("Invalid option. Please enter 1, 2, or 3.")
