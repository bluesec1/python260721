from pathlib import Path
import shutil

DOWNLOADS_DIR = Path(r"C:\Users\student\Downloads")
TARGET_DIRS = {
    "images": [".jpg", ".jpeg", ".png"],
    "data": [".csv", ".xlsx"],
    "docs": [".txt", ".doc", ".pdf"],
    "archive": [".zip", ".exe"],
}


def ensure_directories(base_dir: Path) -> dict[str, Path]:
    directories = {}
    for name in TARGET_DIRS:
        target = base_dir / name
        target.mkdir(parents=True, exist_ok=True)
        directories[name] = target
    return directories


def move_files(source_dir: Path, targets: dict[str, Path]) -> None:
    if not source_dir.exists() or not source_dir.is_dir():
        print(f"Source folder does not exist: {source_dir}")
        return

    for item in source_dir.iterdir():
        if not item.is_file():
            continue

        ext = item.suffix.lower()
        for folder_name, extensions in TARGET_DIRS.items():
            if ext in extensions:
                destination = targets[folder_name] / item.name
                print(f"Moving {item.name} -> {targets[folder_name]}")
                shutil.move(str(item), str(destination))
                break


def main() -> None:
    targets = ensure_directories(DOWNLOADS_DIR)
    move_files(DOWNLOADS_DIR, targets)


if __name__ == "__main__":
    main()
