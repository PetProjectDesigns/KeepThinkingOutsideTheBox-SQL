# ----------------- Score Analyzer -----------------

import array as arr

# Create an array of integer scores
scores = arr.array('i', [85, 92, 78, 88, 90])

# Display all scores
print("Student Scores:")
for i, score in enumerate(scores, start=1):
    print(f"Student {i}: {score}")
print("-" * 30)

# Calculate basic statistics
average = sum(scores) / len(scores)
highest = max(scores)
lowest = min(scores)

print(f"Average Score : {average:.2f}")
print(f"Highest Score : {highest}")
print(f"Lowest Score  : {lowest}")
print("-" * 30)

# Add a new score
new_score = 95
scores.append(new_score)
print(f"Added new score: {new_score}")
print("Updated Scores:", list(scores))

# Optional: Filter passing scores (>= 80)
passing = [score for score in scores if score >= 80]
print("\nPassing Scores (>= 80):", passing)

# Optional: Sort scores (convert to list first)
sorted_scores = sorted(scores)
print("\nSorted Scores:", sorted_scores)