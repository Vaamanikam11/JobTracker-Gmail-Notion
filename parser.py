import re

def extract_job_data(subject: str, snippet: str, headers: dict):
    """
    Dynamically extract company name, role, and source platform
    from a job application confirmation email.
    """

    text = f"{subject} {snippet}".strip()
    company = None
    role = "Applied Role"
    source = "Gmail"

    # Regex patterns for company extraction
    patterns = [
        r"thank you for applying to ([A-Za-z0-9&\-\.\'! ]+)",
        r"thank you for your application to ([A-Za-z0-9&\-\.\'! ]+)",
        r"application received at ([A-Za-z0-9&\-\.\'! ]+)",
        r"we (?:received|have received) your application to ([A-Za-z0-9&\-\.\'! ]+)",
        r"your application to ([A-Za-z0-9&\-\.\'! ]+)",
        r"applying to ([A-Za-z0-9&\-\.\'! ]+)",
        r"applied to ([A-Za-z0-9&\-\.\'! ]+)"
    ]

    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            company = match.group(1).strip(" -.!:").title()
            break

    # Fallback: extract from sender
    if not company:
        sender = headers.get("From", "")
        m = re.search(r"([A-Za-z0-9&\-\.\'! ]+)(?: Hiring| Careers| Team)?", sender)
        if m:
            company = m.group(1).strip(" -.!").title()

    if not company:
        company = "Unknown Company"

    return {
        "company": company,
        "role": role,
        "source": source
    }
