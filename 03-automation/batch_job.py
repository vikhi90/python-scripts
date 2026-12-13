"""Simple batch job automation.

Processes every .csv file in the input folder, writes a cleaned copy to the
output folder, moves the original to a processed folder, and logs each step.

Run manually:   python batch_job.py
Schedule it:    cron (Linux/Mac) or Task Scheduler (Windows)
"""

import csv
import logging
import shutil
from datetime import datetime
from pathlib import Path

INPUT_DIR = Path("input")
OUTPUT_DIR = Path("output")
PROCESSED_DIR = Path("processed")
LOG_FILE = Path("batch_job.log")

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)


def process_file(path: Path) -> int:
    """Clean one CSV: trim spaces and drop empty rows. Returns rows written."""
    rows_written = 0
    out_path = OUTPUT_DIR / f"{path.stem}_clean.csv"

    with path.open(newline="", encoding="utf-8") as src, \
         out_path.open("w", newline="", encoding="utf-8") as dst:
        reader = csv.reader(src)
        writer = csv.writer(dst)
        for row in reader:
            cleaned = [cell.strip() for cell in row]
            if any(cleaned):  # skip blank rows
                writer.writerow(cleaned)
                rows_written += 1
    return rows_written


def main() -> None:
    for folder in (INPUT_DIR, OUTPUT_DIR, PROCESSED_DIR):
        folder.mkdir(exist_ok=True)

    files = sorted(INPUT_DIR.glob("*.csv"))
    logging.info("Batch started: %d file(s) found", len(files))

    success, failed = 0, 0
    for path in files:
        try:
            rows = process_file(path)
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            shutil.move(str(path), PROCESSED_DIR / f"{path.stem}_{stamp}{path.suffix}")
            logging.info("OK: %s (%d rows)", path.name, rows)
            success += 1
        except Exception as exc:  # keep going if one file fails
            logging.error("FAILED: %s (%s)", path.name, exc)
            failed += 1

    logging.info("Batch finished: %d succeeded, %d failed", success, failed)
    print(f"Done. {success} succeeded, {failed} failed. See {LOG_FILE}.")


if __name__ == "__main__":
    main()
