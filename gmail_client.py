from datetime import datetime, timezone
import pytz

def fetch_recent_messages(service, max_results=50):
    """Fetch only today's job confirmation emails (EST)."""

    est = pytz.timezone("America/New_York")
    today_start = datetime.now(est).replace(hour=0, minute=0, second=0, microsecond=0)
    after_epoch = int(today_start.astimezone(timezone.utc).timestamp())

    query = (
        f'subject:("application received" OR "thank you for applying" OR '
        f'"we\'ve received your application" OR "application submitted") '
        f'after:{after_epoch}'
    )

    results = (
        service.users()
        .messages()
        .list(userId="me", q=query, maxResults=max_results)
        .execute()
    )

    messages = results.get("messages", [])
    return messages
