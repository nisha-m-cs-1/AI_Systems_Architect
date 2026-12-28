import time

def measure_speed(func):
    def wrapper(claim, reference):
        start = time.time()
        result = func(claim, reference)
        end = time.time()
        print("Speed:", round((end - start) * 1000, 3), "ms")
        return result
    return wrapper

@measure_speed
def verify_claim(claim, reference):
    claim_words = set(claim.lower().split())
    ref_words = set(reference.lower().split())
    score = (len(claim_words & ref_words) / len(claim_words)) * 100
    if score >= 75.0:
        return "Auto-Approved"
    return "Needs Review"

print("Verdict:", verify_claim("Reliable AI", "Reliable AI systems"))