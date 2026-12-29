def stream_claims(claim_list):
    for claim in claim_list:
        cleaned = claim.strip().upper()
        yield cleaned

claims = ["  reliable ai  ", "  neural nlp ", "  evidence gate  "]

for item in stream_claims(claims):
    print("Streamed Claim:", item)
