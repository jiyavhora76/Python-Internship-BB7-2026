employees = {
    "Aayat": 45000,
    "Ruhi": 60000,
    "Sanu": 75000,
    "Nisha": 55000,
    "Mahi": 90000,
    "Sujan": 80000
}

sorted_employees = sorted(
    employees.items(),
    key=lambda x: x[1],
    reverse=True
)

print("Top 3 Highest Paid Employees:")

for name, salary in sorted_employees[:3]:
    print(name, ":", salary)