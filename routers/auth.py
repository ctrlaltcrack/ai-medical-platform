# routers/auth.py

from utils.security import verify_password, get_password_hash
from fastapi import APIRouter, Form, Depends, HTTPException, Request, Cookie
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import random
import hashlib

from database import SessionLocal
from models import User, OTPVerification
from utils.otp_sender import send_otp
from jose import jwt
from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory="templates")
router = APIRouter()

SECRET_KEY = "SUPER_SECRET_KEY"
ALGORITHM = "HS256"

def get_db(): 
    db = SessionLocal()
    try: 
        yield db 
    finally: 
        db.close()

def create_token(user_id: int, role: str):
    payload = {
        "user_id": user_id,
        "role": role
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


# ---------------- LOGIN PAGE ----------------

@router.get("/login", response_class=HTMLResponse)
def login_page(request: Request, role: str = "patient"):
    return templates.TemplateResponse(
        "login.html",
        {"request": request, "role": role}
    )
@router.post("/login")
def login_user(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    role: str = Form(...),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.email == email).first()
    print("EMAIL:", email)

    user = db.query(User).filter(User.email == email).first()
    print("USER FROM DB:", user)
    print("ROLE FROM FORM:", role)
    print("ROLE IN DB:", user.role)

    if user:
        print("HASH IN DB:", user.password)
        print("VERIFY RESULT:", verify_password(password, user.password))

    if not user or not verify_password(password, user.password):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    if user.role != role:
        raise HTTPException(status_code=400, detail="Invalid credentials")

    # Generate OTP
    from utils.otp_sender import generate_otp
    otp, otp_hash, expiry = generate_otp()

    otp_entry = OTPVerification(
        user_id=user.id,
        otp_hash=otp_hash,
        expiry_time=expiry,
        is_used=False
    )

    db.add(otp_entry)
    db.commit()

    send_otp(user.email, otp)

    return templates.TemplateResponse(
        "verify_otp.html",
        {
            "request": request,
            "email": email
        }
    )

# ---------------- VERIFY OTP ----------------

@router.post("/verify-otp")
def verify_otp(
    email: str = Form(...),
    user_otp: str = Form(...),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.email == email).first()

    otp_record = db.query(OTPVerification).filter(
        OTPVerification.user_id == user.id,
        OTPVerification.is_used == False
    ).order_by(OTPVerification.otp_id.desc()).first()

    if not otp_record or datetime.utcnow() > otp_record.expiry_time:
        raise HTTPException(status_code=400, detail="OTP expired")

    entered_hash = hashlib.sha256(str(user_otp).encode()).hexdigest()

    if entered_hash != otp_record.otp_hash:
        raise HTTPException(status_code=400, detail="Invalid OTP")

    otp_record.is_used = True
    user.last_activity = datetime.utcnow()
    db.commit()

    token = create_token(user.id, user.role)

    role_route_map = {
        "patient": "/patient/dashboard",
        "doctor": "/doctor/dashboard",
        "admin": "/admin/dashboard",
        "transaction_manager": "/transaction/dashboard",
    }

    if user.must_change_password:
        response = RedirectResponse(
            url="/auth/change-password",
            status_code=302
        )
    else:
        response = RedirectResponse(
            url=role_route_map[user.role],
            status_code=302
        )


    response.set_cookie("access_token", token, httponly=True)
    return response


# ---------------- SESSION CHECK ----------------

def get_current_user(
    access_token: str = Cookie(None),
    db: Session = Depends(get_db)
):
    if not access_token:
        raise HTTPException(status_code=401, detail="Not logged in")

    try:
        payload = jwt.decode(access_token, SECRET_KEY, algorithms=[ALGORITHM])
    except:
        raise HTTPException(status_code=401, detail="Invalid token")

    user = db.query(User).filter(User.id == payload["user_id"]).first()

    if not user:
        raise HTTPException(status_code=401)

    if datetime.utcnow() - user.last_activity > timedelta(minutes=30):
        raise HTTPException(status_code=401, detail="Session expired")

    user.last_activity = datetime.utcnow()
    db.commit()

    return {
        "id": user.id,
        "role": user.role,
        "sub": user.email,
        "must_change_password": user.must_change_password
    }
@router.get("/change-password", response_class=HTMLResponse)
def change_password_page(request: Request):
    return templates.TemplateResponse(
        "change_password.html",
        {"request": request}
    )
@router.post("/change-password")
def change_password(
    request: Request,
    new_password: str = Form(...),
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    db_user = db.query(User).filter(User.id == user["id"]).first()

    db_user.password = get_password_hash(new_password)
    db_user.must_change_password = False
    db.commit()

    role_route_map = {
        "patient": "/patient/dashboard",
        "doctor": "/doctor/dashboard",
        "admin": "/admin/dashboard",
        "transaction_manager": "/transaction/dashboard",
    }

    return RedirectResponse(
        url=role_route_map[user["role"]],
        status_code=302
    )
