from notion_client import Client
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

print("🔍 NOTION_TOKEN:", os.getenv("NOTION_TOKEN")[:12], "...")
print("🔍 NOTION_DB_ID:", os.getenv("NOTION_DB_ID"))

# Initialize Notion client
notion = Client(auth=os.getenv("NOTION_TOKEN"))
db_id = os.getenv("NOTION_DB_ID")

# Retrieve database info
try:
    db = notion.databases.retrieve(db_id)
    print("✅ Successfully connected to Notion!")
    print("📘 Database name:", db["title"][0]["plain_text"])
except Exception as e:
    print("❌ Error connecting to Notion:")
    print(e)
