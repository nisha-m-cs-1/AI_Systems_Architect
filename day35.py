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

    def strict_check(self, claim, reference):
        result = self.verify(claim, reference)
        return "[MEDICAL/LEGAL STRICT MODE] " + result

standard_bot = ClaimVerifier(75.0)
medical_bot = StrictVerifier()

print("Standard Bot:", standard_bot.verify("Reliable AI models", "Reliable AI systems"))
print("Medical Bot:", medical_bot.strict_check("Reliable AI models", "Reliable AI systems"))
