from pathlib import Path

# Get the current folder
file_path = Path("notes.txt")

# Create notes.txt if it does not exist
if not file_path.exists():
    file_path.write_text("This is my notes file.")
    print("notes.txt created successfully!")

# Print file size and extension
print("File name:", file_path.name)
print("File size:", file_path.stat().st_size, "bytes")
print("File extension:", file_path.suffix)