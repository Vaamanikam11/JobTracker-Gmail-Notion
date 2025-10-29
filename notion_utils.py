import os
from notion_client import Client
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
NOTION_TOKEN = os.getenv("NOTION_TOKEN")
NOTION_DB_ID = os.getenv("NOTION_DB_ID")

notion = Client(auth=NOTION_TOKEN)

def _already_exists(company: str, date_iso: str, source: str) -> bool:
    """
    Prevent duplicates in Notion by checking same Company + Date + Source.
    """
    try:
        resp = notion.databases.query(
            **{
                "database_id": NOTION_DB_ID,
                "filter": {
                    "and": [
                        {"property": "Company", "title": {"equals": company}},
                        {"property": "Source", "rich_text": {"equals": source}},
                        {"property": "Date", "date": {"equals": date_iso}},
                    ]
                },
                "page_size": 1
            }
        )
        return len(resp.get("results", [])) > 0
    except Exception:
        # If query fails for any reason, don't block insertion
        return False

def add_to_notion(company: str, role: str, source: str, date_iso: str) -> bool:
    """
    Adds a row to the Notion DB if not already present.
    Returns True if inserted, False if skipped/failed.
    """
    if _already_exists(company, date_iso, source):
        print(f"↩️  Skipped duplicate for {company} [{source}] on {date_iso}")
        return False

    try:
        notion.pages.create(
            **{
                "parent": {"database_id": NOTION_DB_ID},
                "properties": {
                    "Company": {"title": [{"text": {"content": company}}]},
                    "Role": {"rich_text": [{"text": {"content": role}}]},
                    "Source": {"rich_text": [{"text": {"content": source}}]},
                    "Date": {"date": {"start": date_iso}},
                },
            }
        )
        print(f"✅ Added to Notion → {company}  ({role})  [{source}]  {date_iso}")
        return True
    except Exception as e:
        print(f"⚠️ Failed to add entry to Notion: {e}")
        return False
