class ClaimVerifier:
    default_threshold = 75.0

    def __init__(self, mode_name, threshold):
        self.mode_name = mode_name
        self.threshold = threshold

    @staticmethod
    def tokenize(text):
        return set(text.lower().split())

    @classmethod
    def medical_preset(cls):
        return cls("Strict Medical Mode", 95.0)

    def verify(self, claim, reference):
        claim_words = ClaimVerifier.tokenize(claim)
        ref_words = ClaimVerifier.tokenize(reference)

        if len(claim_words) == 0:
            return "Empty Claim"

        score = (len(claim_words & ref_words) / len(claim_words)) * 100
        if score >= self.threshold:
            return f"[{self.mode_name}] Auto-Approved"
        return f"[{self.mode_name}] Needs Review"

standard_bot = ClaimVerifier("Standard Mode", 75.0)
medical_bot = ClaimVerifier.medical_preset()

print(standard_bot.verify("Reliable AI", "Reliable AI systems"))
print(medical_bot.verify("Reliable AI", "Reliable AI systems"))
