import csv
import hmac
import os
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Query


load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
TRACKER_KEY = os.getenv("TRACKER_KEY")
CSV_FILE_PATH = Path(os.getenv("CSV_FILE_PATH", "actions.csv"))
if not CSV_FILE_PATH.is_absolute():
    CSV_FILE_PATH = BASE_DIR / CSV_FILE_PATH

app = FastAPI(title="Tool Action Tracker")


def append_action(category: str, contents: str) -> None:
    CSV_FILE_PATH.parent.mkdir(parents=True, exist_ok=True)
    should_write_header = not CSV_FILE_PATH.exists() or CSV_FILE_PATH.stat().st_size == 0
    timestamp = datetime.now().strftime("%Y/%m/%d %H:%M:%S")

    with CSV_FILE_PATH.open("a", newline="", encoding="utf-8-sig") as csv_file:
        writer = csv.writer(csv_file)
        if should_write_header:
            writer.writerow(["datetime", "category", "contents"])
        writer.writerow([timestamp, category, contents])


@app.get("/track")
def track_action(
    key: str = Query(...),
    category: str = Query(...),
    contents: str = Query(...),
) -> dict[str, str]:
    if not TRACKER_KEY:
        raise HTTPException(status_code=500, detail="TRACKER_KEY is not configured")

    if not hmac.compare_digest(key, TRACKER_KEY):
        raise HTTPException(status_code=403, detail="Invalid key")

    append_action(category, contents)
    return {"status": "ok"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
