import os
import shutil
from datetime import datetime


def human_size(num_bytes):
    """Convert raw bytes into a readable unit (KB, MB, GB, etc.)."""
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if num_bytes < 1024:
            return f"{num_bytes:.1f} {unit}"
        num_bytes /= 1024
    return f"{num_bytes:.1f} PB"


def disk_usage(path):
    """Return total, used, free space (in bytes) and free percentage."""
    total, used, free = shutil.disk_usage(path)
    free_pct = (free / total) * 100 if total > 0 else 0
    return total, used, free, free_pct


def folder_size(path):
    """Walk through a folder and return the total size of all files in bytes."""
    total = 0
    for root, _, files in os.walk(path):
        for name in files:
            filepath = os.path.join(root, name)
            try:
                total += os.path.getsize(filepath)
            except (PermissionError, FileNotFoundError, OSError):
                continue
    return total


def largest_files(path, n=5):
    """Return the top n largest files as (size_bytes, filepath) tuples."""
    files_list = []
    for root, _, files in os.walk(path):
        for name in files:
            filepath = os.path.join(root, name)
            try:
                size = os.path.getsize(filepath)
                files_list.append((size, filepath))
            except (PermissionError, FileNotFoundError, OSError):
                continue
    files_list.sort(key=lambda item: item[0], reverse=True)
    return files_list[:n]


def log_summary(timestamp, free_pct, target_folder, total_folder_bytes):
    """Append one summary line to health_log.txt without overwriting old logs."""
    line = (
        f"{timestamp} | Free Disk: {free_pct:.1f}% | "
        f"Folder: {target_folder} | Size: {human_size(total_folder_bytes)}\n"
    )
    with open("health_log.txt", "a", encoding="utf-8") as log_file:
        log_file.write(line)


def main():
    user_input = input(
        "Enter the folder path to scan (press Enter for current folder): "
    ).strip()
    target_folder = user_input if user_input else os.getcwd()

    if not os.path.isdir(target_folder):
        print(f"Sorry, the folder '{target_folder}' does not exist. Please check the path.")
        return

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total, used, free, free_pct = disk_usage(target_folder)
    f_size = folder_size(target_folder)
    top_files = largest_files(target_folder, n=5)

    print("\n=== System Health Snapshot ===")
    print(f"Timestamp : {now}")
    print(f"Scanned   : {target_folder}")
    print(
        f"Disk      : {human_size(total)} total | "
        f"{human_size(used)} used | {human_size(free)} free ({free_pct:.1f}% free)"
    )
    print(f"Folder    : {human_size(f_size)}")
    print("\nTop 5 Largest Files:")
    if top_files:
        for idx, (size, path) in enumerate(top_files, start=1):
            print(f"  {idx}. {human_size(size):>9}  {path}")
    else:
        print("  No readable files found.")

    log_summary(now, free_pct, target_folder, f_size)
    print("\nSummary appended to health_log.txt")


if __name__ == "__main__":
    main()