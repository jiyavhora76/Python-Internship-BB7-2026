students = [
    {"name": "Jiya", "marks": 88},
    {"name": "Yushra", "marks": 95},
    {"name": "Zainab", "marks": 72},
    {"name": "Hania", "marks": 91}
]

highest_student = students[0]

for student in students:
    if student["marks"] > highest_student["marks"]:
        highest_student = student
        
print("Topper Student:", highest_student["name"])
print("Highest Marks:", highest_student["marks"])