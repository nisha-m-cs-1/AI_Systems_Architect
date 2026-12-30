import numpy as np

matched_words = np.array([3, 1, 4, 2])
total_words = np.array([4, 5, 4, 4])

scores = (matched_words / total_words) * 100

print("Confidence Scores (%):", scores)
print("Average Confidence (%):", np.mean(scores))
print("Auto-Approved (>= 75%):", scores >= 75.0)