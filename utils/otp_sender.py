import smtplib
import random
import hashlib
from datetime import datetime, timedelta
from email.message import EmailMessage

# ---------------- CONFIG ----------------

DEV_MODE = True   # ✅ True for development | ❌ Make False in production

EMAIL = "aimedicalconsultancy@gmail.com"
APP_PASSWORD = "vojg cfdb drfp nlbj"

# ---------------- OTP GENERATION ----------------

def generate_otp():
    otp = random.randint(100000, 999999)
    otp_hash = hashlib.sha256(str(otp).encode()).hexdigest()
    expiry = datetime.now() + timedelta(minutes=5)
    return otp, otp_hash, expiry

# ---------------- SEND OTP ----------------

def send_otp(receiver_email, otp):

    # ✅ DEV MODE — no email, print in terminal
    if DEV_MODE:
        print("\n" + "="*50)
        print(f"🔐 OTP for {receiver_email} is: {otp}")
        print("="*50 + "\n")
        return

    # ✅ PRODUCTION MODE — send real email
    msg = EmailMessage()
    msg['Subject'] = 'Hospital Login OTP'
    msg['From'] = EMAIL
    msg['To'] = receiver_email
    msg.set_content(f'Your OTP is {otp}. Valid for 5 minutes.')

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(EMAIL, APP_PASSWORD)
        server.send_message(msg)
