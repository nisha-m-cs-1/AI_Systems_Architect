class ClaimVerifier:
    def __init__(self, threshold):
        self.threshold = threshold

    def verify(self, claim, reference):
        claim_words = set(claim.lower().split())
        ref_words = set(reference.lower().split())

        if len(claim_words) == 0:
            return "Empty Claim"

        score = (len(claim_words & ref_words) / len(claim_words)) * 100

        if score >= self.threshold:
            return "Auto-Approved"
        else:
            return "Needs Review"

gatekeeper = ClaimVerifier(75.0)

print("Test 1:", gatekeeper.verify("Reliable AI", "Reliable AI systems"))
print("Test 2:", gatekeeper.verify("Quantum solar batteries", "Cryogenic processors"))
