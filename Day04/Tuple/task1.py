def student_marks(marks):
    lowest = min(marks)
    highest = max(marks)
    average = sum(marks) / len(marks)

    return (lowest, highest, average)

marks = [85, 90, 75, 60, 95]

lowest, highest, average = student_marks(marks)

print("Lowest mark:", lowest)
print("Highest mark:", highest)
print("Average mark:", average)