from pathlib import Path

# Check if backup folder exists
backup_folder = Path("backup")

if not backup_folder.exists():
    backup_folder.mkdir()
    print("Backup folder created successfully!")
else:
    print("Backup folder already exists.")