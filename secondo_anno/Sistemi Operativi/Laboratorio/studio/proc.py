#!/usr/bin/env python3
import os
import subprocess
from collections import defaultdict
from pathlib import Path

res = subprocess.run(["id", "-u"], capture_output=True, text=True, check=True)
my_uid = res.stdout.strip()
processes = defaultdict(list)

for proc_dir in Path("/proc").glob("[0-9]*"):
    status_file = proc_dir / "status"
    try:
        with open(status_file, "r") as f:
            for line in f:
                if line.startswith("Uid:"):
                    real_uid = line.split()[1]  # Uid: real effective saved fs (index 1 is real uid)
                    if real_uid == my_uid:
                        pid = proc_dir.name
                        try:
                            exe_path = (proc_dir / "exe").resolve()
                        except (PermissionError, FileNotFoundError):
                            exe_path = proc_dir / "comm"
                        processes[str(exe_path)].append(pid)
                    break
    except (PermissionError, FileNotFoundError, RuntimeError):
        continue

for exe, pids in processes.items():
    print(f"{exe} {' '.join(pids)}")
