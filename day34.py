import json

class ClaimVerifier:
    def __init__(self, threshold):
        self.threshold = threshold
        self.logs = []

    def load_from_json(self, filename):
        try:
            with open(filename, "r") as file:
                self.logs = json.load(file)
            print("Loaded", len(self.logs), "previous logs from", filename)
        except FileNotFoundError:
            self.logs = []
            print("No existing file found. Starting fresh log.")

    def verify(self, claim, reference):
        claim_words = set(claim.lower().split())
        ref_words = set(reference.lower().split())

        if len(claim_words) == 0:
            status = "Empty Claim"
        else:
            score = (len(claim_words & ref_words) / len(claim_words)) * 100
            if score >= self.threshold:
                status = "Auto-Approved"
            else:
                status = "Needs Review"

        self.logs.append({"claim": claim, "status": status})
        return status

    def save_to_json(self, filename):
        with open(filename, "w") as file:
            json.dump(self.logs, file, indent=4)
        print("Total logs now saved:", len(self.logs))

gatekeeper = ClaimVerifier(75.0)
gatekeeper.load_from_json("class_audit.json")
gatekeeper.verify("Neural NLP models", "Deep neural NLP models")
gatekeeper.save_to_json("class_audit.json")