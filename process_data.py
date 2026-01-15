import pandas as pd
import json
from datetime import datetime
import smtplib
from email.message import EmailMessage
from twilio.rest import Client

# ================= FILES =================
EXCEL_FILE = "software_data.xlsx"
JSON_FILE = "software_data.json"

# ================= EMAIL CONFIG =================
SENDER_EMAIL = "labdhidoshi5116@gmail.com"
SENDER_PASSWORD = "ehhm hluq mfre hcus"
PROVIDER_EMAIL = "labdhidoshi5116@gmail.com"

# ================= TWILIO CONFIG =================
TWILIO_SID = "your_twilio_sid"
TWILIO_AUTH = "your_twilio_auth_token"
TWILIO_WHATSAPP = "whatsapp:+14155238886"  # Twilio sandbox

client = Client(TWILIO_SID, TWILIO_AUTH)

# ================= FUNCTIONS =================
def send_email(to, subject, body):
    msg = EmailMessage()
    msg["From"] = SENDER_EMAIL
    msg["To"] = to
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)

def send_whatsapp(to, message):
    client.messages.create(
        from_=TWILIO_WHATSAPP,
        to=f"whatsapp:+91{int(to)}",
        body=message
    )

# ================= MAIN LOGIC =================
df = pd.read_excel(EXCEL_FILE)
today = datetime.today().date()
json_data = []

for _, row in df.iterrows():
    expiry_date = row["expiration_date"].date()
    days_left = (expiry_date - today).days

    record = {
        "software_name": row["software_name"],
        "issue_date": str(row["issue_date"].date()),
        "expiration_date": str(expiry_date),
        "customer_name": row["customer_name"],
        "email": row["email"],
        "customer_phone": int(row["customer_phone"]),
        "renewal_price": row["renewal_price"],
        "days_left": days_left
    }

    json_data.append(record)

    # 🔔 PROVIDER – 10 DAYS
    if days_left == 10:
        send_email(
            PROVIDER_EMAIL,
            "🔔 Software Expiry Alert (10 Days)",
            f"{row['software_name']} for {row['customer_name']} expires in 10 days."
        )

    # 📧 + 📱 CUSTOMER – 7 DAYS
    if days_left == 7:
        send_email(
            row["email"],
            "⏰ Software Expiry Reminder",
            f"""Dear {row['customer_name']},

Your software "{row['software_name']}" expires on {expiry_date}.
Renewal Amount: ₹{row['renewal_price']}.

Please renew on time."""
        )

        send_whatsapp(
            row["customer_phone"],
            f"""⏰ Software Expiry Alert

Hi {row['customer_name']},
Your software *{row['software_name']}* expires on {expiry_date}.
Renewal Amount: ₹{row['renewal_price']}."""
        )

# ================= WRITE JSON =================
with open(JSON_FILE, "w") as f:
    json.dump(json_data, f, indent=4)

print("✅ Excel synced | JSON updated | Reminders sent")
