import os
import time
import json
import logging
from datetime import datetime
import pytz
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
from gmail_client import fetch_recent_messages
from parser import extract_job_data
from notion_utils import add_to_notion

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]
SYNC_FILE = "synced_ids.json"

def setup_logging():
    logging.basicConfig(level=logging.INFO, format="%(message)s")

def get_gmail_service():
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    return build("gmail", "v1", credentials=creds, cache_discovery=False)

def load_synced_ids():
    if os.path.exists(SYNC_FILE):
        try:
            with open(SYNC_FILE, "r") as f:
                return set(json.load(f))
        except:
            return set()
    return set()

def save_synced_ids(ids):
    with open(SYNC_FILE, "w") as f:
        json.dump(list(ids), f)

def reset_if_new_day():
    """Reset synced_ids.json at midnight EST."""
    est = pytz.timezone("America/New_York")
    today_str = datetime.now(est).strftime("%Y-%m-%d")

    last_reset_file = "last_reset.json"
    last_reset_date = None

    if os.path.exists(last_reset_file):
        try:
            with open(last_reset_file, "r") as f:
                last_reset_date = json.load(f).get("date")
        except:
            pass

    if last_reset_date != today_str:
        logging.info("🌅 New day detected — resetting synced_ids.json...")
        if os.path.exists(SYNC_FILE):
            os.remove(SYNC_FILE)
        with open(last_reset_file, "w") as f:
            json.dump({"date": today_str}, f)

def process_once():
    reset_if_new_day()  # ✅ new line — auto-reset cache daily

    service = get_gmail_service()
    est = pytz.timezone("America/New_York")
    today = datetime.now(est).date().isoformat()

    synced_ids = load_synced_ids()
    new_synced = set()

    messages = fetch_recent_messages(service)
    logging.info(f"📬 Found {len(messages)} total matching messages.")

    added_count = 0
    for msg in messages:
        msg_id = msg["id"]
        if msg_id in synced_ids:
            continue

        msg_data = (
            service.users()
            .messages()
            .get(userId="me", id=msg_id, format="metadata", metadataHeaders=["From", "Subject", "Date"])
            .execute()
        )

        headers = {h["name"]: h["value"] for h in msg_data["payload"]["headers"]}
        subject = headers.get("Subject", "")
        snippet = msg_data.get("snippet", "")

        job_data = extract_job_data(subject, snippet, headers)
        add_to_notion(job_data["company"], job_data["role"], job_data["source"], today)

        new_synced.add(msg_id)
        added_count += 1

    synced_ids.update(new_synced)
    save_synced_ids(synced_ids)

    logging.info(f"Cycle complete. Scanned {len(messages)} | New rows {added_count}. Sleeping 5 min...\n")

def main():
    setup_logging()
    logging.info("🚀 JobTracker Auto-Sync started — checking every 5 minutes...")
    while True:
        try:
            process_once()
            time.sleep(300)
        except Exception as e:
            logging.error(f"Fatal error: {e}")
            time.sleep(300)

if __name__ == "__main__":
    main()
