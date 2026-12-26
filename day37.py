class ClaimVerifier:
    def __init__(self, name, threshold):
        self.name = name
        self.threshold = threshold
        self.logs = []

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

    def __len__(self):
        return len(self.logs)

    def __str__(self):
        return f"Verifier '{self.name}' (Threshold: {self.threshold}% | Checked: {len(self.logs)})"

gatekeeper = ClaimVerifier("CSA-2027 Gatekeeper", 75.0)
gatekeeper.verify("Reliable AI", "Reliable AI systems")
gatekeeper.verify("Quantum solar batteries", "Cryogenic processors")

print(gatekeeper)
print("Total Logged Claims:", len(gatekeeper))