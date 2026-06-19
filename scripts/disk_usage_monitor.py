#!/usr/bin/env python3
import shutil

THRESHOLD_PERCENT = 80
PATHS = ["/"]

def check_disk(path: str) -> None:
    total, used, free = shutil.disk_usage(path)
    used_percent = round((used / total) * 100, 2)
    status = "OK" if used_percent < THRESHOLD_PERCENT else "WARNING"
    print(f"{path}: {used_percent}% used [{status}]")

if __name__ == "__main__":
    for path in PATHS:
        check_disk(path)
