# Name   : Divyansh Sahariya
# ERP ID : RU-25-10485
#
# Runs all 30 practicals and saves what they print in the outputs folder of each unit.
# Usage:  python run_all.py          (all units)
#         python run_all.py 3        (only Unit 3)

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def command(file):
    if file.suffix == ".pl":
        return ["swipl", "-g", "main", "-t", "halt", str(file)]
    return [sys.executable, str(file)]


def main():
    units = sys.argv[1:] or ["1", "2", "3", "4", "5"]
    failed = 0
    for unit in units:
        folder = ROOT / f"Unit_{unit}"
        (folder / "outputs").mkdir(exist_ok=True)
        for file in sorted(folder.glob("Practical_*.p[ly]")):
            if file.suffix == ".pl" and not shutil.which("swipl"):
                print(f"SKIP  {file.name} (SWI-Prolog is not installed)")
                continue
            result = subprocess.run(command(file), capture_output=True, text=True, encoding="utf-8",
                                    env={**os.environ, "PYTHONIOENCODING": "utf-8"})
            ok = result.returncode == 0 and not result.stderr.strip()
            failed += not ok
            print("OK   " if ok else "ERROR", file.name)
            if ok:
                (folder / "outputs" / f"{file.stem}.txt").write_text(result.stdout, encoding="utf-8")
            else:
                print(result.stderr)
    print("All programs ran correctly." if failed == 0 else f"{failed} program(s) failed.")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
