import os
import shutil
from pathlib import Path

# --- CONFIG ---
SOURCE_DIR = r"C:\Users\YourName\Downloads"   # Folder to organize
ORGANIZED_DIR = r"C:\Users\YourName\Downloads\Organized"  # Output folder

# File type categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".wmv"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar"],
    "Code": [".py", ".js", ".html", ".css", ".c", ".cpp", ".java"],
}

def get_category(extension):
    """Return the category name for a given file extension."""
    for category, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return category
    return "Other"

def organize_files():
    source = Path(SOURCE_DIR)
    output = Path(ORGANIZED_DIR)

    # Create output directory if missing
    output.mkdir(exist_ok=True)

    for file in source.iterdir():
        if file.is_file():
            ext = file.suffix
            category = get_category(ext)

            category_folder = output / category
            category_folder.mkdir(exist_ok=True)

            destination = category_folder / file.name

            # Avoid overwriting files
            if destination.exists():
                destination = category_folder / f"{file.stem}_copy{file.suffix}"

            shutil.move(str(file), str(destination))
            print(f"Moved: {file.name} → {category}/")

    print("\n✔ File organization complete!")

if __name__ == "__main__":
    organize_files()
