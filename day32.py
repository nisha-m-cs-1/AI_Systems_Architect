class ClaimVerifier:
    def __init__(self, threshold):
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

    def summary(self):
        print("Total Checked:", len(self.logs))
        for entry in self.logs:
            print("-", entry["claim"], "-->", entry["status"])

gatekeeper = ClaimVerifier(75.0)
gatekeeper.verify("Reliable AI", "Reliable AI systems")
gatekeeper.verify("Quantum solar batteries", "Cryogenic processors")
gatekeeper.summary()
