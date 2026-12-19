from pathlib import Path
import shutil

print("===== JPG FILE ORGANIZER =====")

source_text = input("Enter the folder path containing JPG files: ").strip()
destination_text = input("Enter the destination folder path: ").strip()

source_folder = Path(source_text).expanduser()
destination_folder = Path(destination_text).expanduser()

if not source_folder.exists() or not source_folder.is_dir():
    print("Error: The source folder does not exist.")
else:
    if source_folder.resolve() == destination_folder.resolve():
        print("Error: Source and destination folders must be different.")
    else:
        destination_folder.mkdir(parents=True, exist_ok=True)
        moved_count = 0

        for file_path in source_folder.iterdir():
            if file_path.is_file() and file_path.suffix.lower() in [".jpg", ".jpeg"]:
                target_path = destination_folder / file_path.name

                # Avoid overwriting a file with the same name.
                if target_path.exists():
                    print(f"Skipped (name already exists): {file_path.name}")
                    continue

                shutil.move(str(file_path), str(target_path))
                print(f"Moved: {file_path.name}")
                moved_count += 1

        print(f"\nFinished. {moved_count} image file(s) moved.")
