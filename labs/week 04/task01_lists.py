"""Lab 04 - Task 1: Working with Lists."""

HIGH_SCORE_THRESHOLD = 0.85

accuracies = [0.82, 0.91, 0.87, 0.78, 0.93, 0.85]

print("First:", accuracies[0])
print("Last:", accuracies[-1])
print("Middle four:", accuracies[1:5])

accuracies.append(0.89)
accuracies.extend([0.84, 0.90])

old_index = accuracies.index(0.78)
accuracies[old_index] = 0.80

print("Updated:", accuracies)

count_high = sum(1 for score in accuracies if score >= HIGH_SCORE_THRESHOLD)
print(f"Scores >= {HIGH_SCORE_THRESHOLD}: {count_high}")
print("Highest:", max(accuracies))
print("Lowest:", min(accuracies))

sorted_desc = sorted(accuracies, reverse=True)
print("Sorted (high to low):", sorted_desc)
print("Original order kept:", accuracies)
