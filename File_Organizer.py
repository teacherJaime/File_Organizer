import os
import shutil
from pathlib import Path

target_path = Path("Downloads")

categories = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Audio": [".mp3", ".wav", ".flac", ".aac"],
    "Archived": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Installers": [".exe", ".msi", ".dmg", ".deb", ".pkg"]
}

def get_category(extension):
    extension = extension.lower()
    for category, extensions in categories.items():
        if extension in extensions:
            return category
    return "Others"

def resolve_unique_name(destination_path):
    if not destination_path.exists():
        return destination_path
    
    counter = 1
    while True:
        new_name = f"{destination_path.stem}_{counter}{destination_path.suffix}"
        new_path = destination_path.with_name(new_name)
        if not new_path.exists():
            return new_path
        counter += 1

def organize_folder(base_path):
    if not base_path.exists():
        print(f"Path {base_path} does not exist.")
        return

    for item in base_path.iterdir():
        if item.is_dir() or item.name == os.path.basename(__file__) or item.name.startswith("."):
            continue

        category = get_category(item.suffix)
        destination_folder = base_path / category
        destination_folder.mkdir(exist_ok=True)

        destination_file = resolve_unique_name(destination_folder / item.name)

        shutil.move(str(item), str(destination_file))
        print(f"Moved: {item.name} -> {category}/{destination_file.name}")

if __name__ == "__main__":
    organize_folder(target_path)
    print("\nOrganization complete!")