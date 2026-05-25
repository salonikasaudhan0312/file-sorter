import argparse
import os
import shutil
from pathlib import Path


FILE_CATEGORIES = {
    "Documents": {"pdf", "doc", "docx", "txt", "md", "odt", "rtf"},
    "Images": {"jpg", "jpeg", "png", "gif", "bmp", "svg", "webp"},
    "Audio": {"mp3", "wav", "aac", "flac", "ogg"},
    "Video": {"mp4", "avi", "mov", "mkv", "wmv"},
    "Archives": {"zip", "tar", "gz", "rar", "7z"},
    "Spreadsheets": {"xls", "xlsx", "csv", "ods"},
    "Presentations": {"ppt", "pptx", "odp"},
    "Code": {"py", "js", "ts", "java", "c", "cpp", "cs", "html", "css", "json", "yaml", "yml"},
}


def get_category(file_path: Path) -> str:
    suffix = file_path.suffix.lstrip(".").lower()
    for category, extensions in FILE_CATEGORIES.items():
        if suffix in extensions:
            return category
    return "Others"


def sort_files(target_dir: Path, dry_run: bool = False) -> int:
    moved_count = 0

    if not target_dir.exists():
        raise FileNotFoundError(f"Directory not found: {target_dir}")
    if not target_dir.is_dir():
        raise NotADirectoryError(f"Not a directory: {target_dir}")

    for entry in target_dir.iterdir():
        if entry.is_file():
            category = get_category(entry)
            destination_dir = target_dir / category
            destination_dir.mkdir(exist_ok=True)
            destination_file = destination_dir / entry.name

            if destination_file.exists():
                base = entry.stem
                suffix = entry.suffix
                counter = 1
                while True:
                    new_name = f"{base}_{counter}{suffix}"
                    destination_file = destination_dir / new_name
                    if not destination_file.exists():
                        break
                    counter += 1

            if dry_run:
                print(f"[DRY RUN] {entry.name} -> {destination_dir.name}/{destination_file.name}")
            else:
                shutil.move(str(entry), str(destination_file))
                print(f"Moved: {entry.name} -> {destination_dir.name}/{destination_file.name}")
            moved_count += 1

    return moved_count


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Sort files in a directory into folders by type."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Target directory to sort (default: current directory).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show actions without moving files.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    target_dir = Path(args.path).resolve()

    try:
        print(f"Sorting files in: {target_dir}")
        if args.dry_run:
            print("Dry run mode enabled. No files will be moved.")

        moved_count = sort_files(target_dir, dry_run=args.dry_run)
        print(f"\nDone. Files processed: {moved_count}")

    except FileNotFoundError as exc:
        print(f"Error: {exc}")
    except NotADirectoryError as exc:
        print(f"Error: {exc}")
    except PermissionError as exc:
        print(f"Permission denied: {exc}")
    except OSError as exc:
        print(f"OS error: {exc}")


if __name__ == "__main__":
    main()
