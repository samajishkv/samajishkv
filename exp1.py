print("Student Grade Calculator")

# Input marks for 5 subjects
marks = []

for i in range(1, 6):
    mark = int(input(f"Enter marks for Subject {i}: "))
    marks.append(mark)

# Calculate total and average
total = sum(marks)
average = total / len(marks)

# Determine grade
if average >= 90:
    grade = "A+"
elif average >= 75:
    grade = "A"
elif average >= 60:
    grade = "B"
elif average >= 50:
    grade = "C"
else:
    grade = "F"

# Display result
print("\n--- Result ---")
print("Total Marks:", total)
print("Average Marks:", round(average, 2))
print("Grade:", grade)
