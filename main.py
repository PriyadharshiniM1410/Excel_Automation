import requests
import pandas as pd

# -----------------------------
# CONFIGURATION
# -----------------------------

EXCEL_FILE = "data.xlsx"

URLS = [
    "https://jsonplaceholder.typicode.com/users"
]

# JSON field -> Excel column
FIELD_MAPPING = {
    "name": "Name",
    "email": "Email",
    "phone": "Phone"
}

# -----------------------------
# HELPER FUNCTIONS
# -----------------------------

def normalize_json(data):
    """Convert JSON object or list into list"""
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        return [data]
    return []

def is_valid_email(email):
    return isinstance(email, str) and "@" in email and "." in email

# -----------------------------
# LOAD EXCEL
# -----------------------------

df = pd.read_excel(EXCEL_FILE)

# Track existing emails to avoid duplicates
existing_emails = set(df["Email"].astype(str))

new_rows = []

# -----------------------------
# MAIN PROCESS
# -----------------------------

for url in URLS:
    try:
        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            print(f"Failed to fetch: {url}")
            continue

        records = normalize_json(response.json())

        for item in records:
            row = {}

            # Map JSON fields to Excel columns
            for json_key, excel_col in FIELD_MAPPING.items():
                row[excel_col] = item.get(json_key)

            row["Source"] = url

            # -----------------
            # VALIDATION
            # -----------------
            if not is_valid_email(row.get("Email")):
                continue

            if not row.get("Phone"):
                continue

            # Duplicate check
            if row["Email"] in existing_emails:
                continue

            existing_emails.add(row["Email"])
            new_rows.append(row)

    except Exception as e:
        print(f"Error processing {url}: {e}")

# -----------------------------
# SAVE TO EXCEL
# -----------------------------

if new_rows:
    new_df = pd.DataFrame(new_rows)
    df = pd.concat([df, new_df], ignore_index=True)
    df.to_excel(EXCEL_FILE, index=False)

print("Automation completed successfully")