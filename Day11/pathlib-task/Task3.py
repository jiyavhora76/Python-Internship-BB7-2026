from pathlib import Path

# Take a relative file path from the user
relative_path = input("Enter a relative file path: ")

# Convert it into an absolute path
full_path = Path(relative_path).resolve()

# Print the absolute path
print("Absolute path:(C:\\Users\\Welcome\\OneDrive\\Documents\\Python-Internship-BB7-2026\\Day11\\pathlib-task\\Task3.py)", full_path)