from abc import ABC, abstractmethod

class BaseVerifier(ABC):
    @abstractmethod
    def verify(self, claim, reference):
        pass

class LexicalVerifier(BaseVerifier):
    def __init__(self, threshold):
        self.threshold = threshold

    def verify(self, claim, reference):
        claim_words = set(claim.lower().split())
        ref_words = set(reference.lower().split())
        score = (len(claim_words & ref_words) / len(claim_words)) * 100
        if score >= self.threshold:
            return "Auto-Approved"
        return "Needs Review"

bot = LexicalVerifier(75.0)
print("Verified Verdict:", bot.verify("Reliable AI", "Reliable AI systems"))