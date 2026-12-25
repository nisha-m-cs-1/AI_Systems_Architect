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

class StrictVerifier(ClaimVerifier):
    def __init__(self):
        super().__init__(95.0)

    def verify(self, claim, reference):
        base_result = super().verify(claim, reference)
        if base_result == "Needs Review":
            return "REJECTED (Strict Mode: Below 95%)"
        return base_result

bots = [ClaimVerifier(75.0), StrictVerifier()]

for bot in bots:
    print(bot.verify("Reliable AI models", "Reliable AI systems"))
