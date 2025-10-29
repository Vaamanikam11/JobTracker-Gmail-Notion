## 🧠 Overview  

This project runs an **auto-sync process** that:  
1. Reads job-related emails (e.g., “Thank you for applying”, “Application received”) directly from your Gmail inbox.  
2. Extracts relevant details like **company name**, **role title**, and **date applied**.  
3. Logs every new application into your Notion table titled **“Job Tracking Application”**.  
4. Runs every 5 minutes automatically — powered by `nohup` in the background.  

No more spreadsheets. No more missed applications. Everything updates in real-time.  

## ⚙️ Tech Stack  

| Category | Tools & APIs Used |
|-----------|------------------|
| 🧩 Language | Python 3.10+ |
| 📧 Email Access | Gmail API (OAuth2 authentication) |
| 🗂 Database | Notion API (REST) |
| 🧠 Automation | `nohup`, JSON checkpoint for state tracking |
| 🕓 Scheduling | 5-minute interval loop with sleep cycle |
| 🧰 Packages | `google-auth`, `google-api-python-client`, `requests`, `python-dotenv` |


##   Set Up
### 1️⃣ Clone the Repository
```bash
git clone https://github.com/Vaamanikam11/JobTracker-Gmail-Notion.git
cd JobTracker-Gmail-Notion
```
### 2️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Configure Environment

Create a .env file with your credentials:

```bash
NOTION_TOKEN=your_notion_secret_key
DATABASE_ID=your_notion_database_id
```

Place your Gmail OAuth credentials in credentials.json (from Google Cloud Console).

### ⚡ Run the Script

To start the tracker:
```bash
nohup /usr/bin/env python3 sync_gmail_to_notion.py >> cron.log 2>&1 &
```

Check logs in real-time:
```bash
tail -f cron.log
```

Stop it anytime:
```bash
pkill -f sync_gmail_to_notion.py
```
### 📸 Example Output
🚀 JobTracker Auto-Sync started — checking every 5 minutes…        \n
📬 Found 12 matching messages.                 
🧠 Parsed 1 new application → Added to Notion.
Cycle complete. Sleeping 5 min…
