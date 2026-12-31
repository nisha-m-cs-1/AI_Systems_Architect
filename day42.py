import numpy as np

claim_vec = np.array([1.0, 0.8, 0.2])
ref_vec = np.array([0.9, 0.85, 0.1])
unrelated_vec = np.array([0.1, 0.0, 0.95])

def cosine_similarity(vec_a, vec_b):
    dot_product = np.dot(vec_a, vec_b)
    norm_a = np.linalg.norm(vec_a)
    norm_b = np.linalg.norm(vec_b)
    return dot_product / (norm_a * norm_b)

sim_match = cosine_similarity(claim_vec, ref_vec)
sim_mismatch = cosine_similarity(claim_vec, unrelated_vec)

print("Matching Evidence Similarity:", round(sim_match * 100, 2), "%")
print("Unrelated Claim Similarity:", round(sim_mismatch * 100, 2), "%")
