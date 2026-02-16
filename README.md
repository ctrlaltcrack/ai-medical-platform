AI Medical Consultancy & Virtual Doctor Platform
1. Project Overview

The AI Medical Consultancy & Virtual Doctor Platform is a FastAPI-based intelligent healthcare system designed to provide AI-assisted medical consultation, structured disease prediction, doctor-validated prescriptions, and a secure static UPI payment system with fraud prevention.

This platform functions as a clinical decision-support system and does not replace licensed medical professionals. It assists both patients and doctors by generating AI-based medical summaries, risk analysis, and structured recommendations.

2. Key Objectives

AI-driven symptom analysis and disease prediction

Doctor-confirmed prescription workflow

Role-Based Access Control (RBAC)

JWT-based secure authentication

Static UPI payment model with UTR validation

Duplicate payment and fraud prevention

Secure and modular FastAPI backend architecture

3. Technology Stack
Backend

FastAPI

Python 3.10+

Uvicorn

SQLAlchemy

PostgreSQL

JWT Authentication (python-jose)

Password hashing using bcrypt

AI / ML

scikit-learn

XGBoost

TensorFlow / PyTorch (model experimentation)

NumPy

Utilities

OpenCV

Pillow

Tesseract (optional OCR)

4. System Architecture

Frontend
→ FastAPI Backend
→ AI Prediction Engine
→ Doctor Review Layer
→ Static UPI Payment Module
→ PostgreSQL Database

FastAPI acts as the orchestration layer managing authentication, role-based access, AI processing, prescription validation, and payment lifecycle.

5. User Roles
Admin

Manages users and system monitoring

Verifies payments

Controls platform operations

Patient

Submits symptoms

Views AI predictions

Receives prescription

Pays via static UPI

Submits UTR number

Doctor

Reviews AI summary

Confirms prescription

Suggests payment

Recommends consultation fee

Transaction Manager

Verifies UTR

Approves or rejects payments

Tracks financial records

6. Authentication & Authorization

JWT-based login system

Role-Based Access Control (RBAC)

Protected API routes using FastAPI dependencies

Strict route-level role enforcement

Payment endpoints accessible only to authenticated users

Each user receives a JWT token after login, and all protected endpoints validate role permissions before granting access.

7. Prescription-Driven Payment Workflow

The system enforces a strict controlled workflow:

Patient submits symptoms

AI generates medical prediction

Doctor reviews case

Prescription marked as CONFIRMED

Doctor or Transaction Manager suggests payment

System calculates:

Final Amount = Doctor Fee + 15% Platform Charge

Static QR / UPI ID displayed

Patient submits UTR number

Admin verifies payment

Access granted only after payment status = SUCCESS

Payment cannot be initiated before prescription confirmation.

8. Static UPI Payment Model

This project intentionally avoids payment gateways.

Features:

Static QR or static UPI ID

No dynamic QR generation

No gateway APIs

UTR mandatory for proof

Screenshot optional

This ensures controlled financial flow and demonstrates backend transaction management logic.

9. UTR Validation & Fraud Prevention

UTR format validation

Duplicate UTR rejection

One UTR = One transaction

Partial payments rejected

Payment lifecycle tracking

Payment Status Flow:

PENDING (Default after submission)

SUCCESS (Approved by Admin/Transaction Manager)

FAILED (Rejected)

Services are unlocked only after SUCCESS.

10. Database Design

Main entities:

Users

Patients

Doctors

Prescriptions

AI Predictions

Payments

Transactions

Feedback

Sensitive data is protected using authentication and access control rules.

11. Security Features

JWT Authentication

Password hashing with bcrypt

Role-Based Access Control

UTR reuse prevention

Service access restriction based on payment status

Secure database transactions

12. Unique Features

AI + Human validation loop

Prescription-triggered payment system

Static UPI with fraud prevention logic

Transparent 15% platform charge model

Complete end-to-end consultation lifecycle

13. How to Run the Project
1. Clone the repository
git clone <repository-url>
cd ai-medical-platform

2. Create virtual environment
python -m venv venv


Activate:

Windows:

venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Run the server
uvicorn main:app --reload


Server will run at:

http://127.0.0.1:8000

14. Academic & Ethical Disclaimer

This platform is a clinical decision-support system designed for educational and research purposes. AI-generated outputs are advisory and not a substitute for licensed medical diagnosis. Emergency conditions must be handled by certified medical professionals.

15. Conclusion

This project demonstrates the integration of:

AI-based medical reasoning

Role-controlled prescription workflow

Static UPI payment validation

Secure JWT authentication

Fraud-resistant transaction management

The system reflects scalable backend design, healthcare workflow control, and secure financial logic suitable for academic review and practical deployment.

