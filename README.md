# PillSync

Intelligent medicine reminder, prescription OCR, and adherence tracking web application built with **FastAPI**, **React (Vite + Tailwind CSS)**, and **SQLAlchemy**.

- **Live App:** [https://pillsync-medication-reminder.vercel.app/](https://pillsync-medication-reminder.vercel.app/)
- **API Docs:** [https://pillsync-medication-reminder.vercel.app/docs](https://pillsync-medication-reminder.vercel.app/docs)

---

## Features

- Role-based dashboards for **Patients**, **Caregivers**, and **Administrators**
- Medication inventory, daily dosage schedules, and interactive dose reminders (`Taken`, `Missed`, `Snooze`)
- AI prescription scanning (OCR) to extract medicines and import schedules
- Stock depletion forecasting, refill alerts, and adherence analytics
- Drug-drug / food-drug safety checks, post-consultation care plans, Emergency SOS, and PDF report export

---

## Clone & Run Locally

### Prerequisites
- Python 3.10+
- Node.js 18+

### 1. Clone the repository
```bash
git clone https://github.com/Aishwarya095/PillSync-Medication-Reminder.git
cd PillSync-Medication-Reminder
```

### 2. Start the Backend
```bash
python -m venv backend/venv
# Windows (PowerShell):
.\backend\venv\Scripts\Activate.ps1
# macOS/Linux:
# source backend/venv/bin/activate

pip install -r backend/requirements.txt
uvicorn backend.app.main:app --reload --port 8000
```

### 3. Start the Frontend
```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173` in your browser.

---

## How to Use

1. **Sign In or Register:** Create an account (or choose a portal role from the sign-in modal) to access the **Patient**, **Caregiver**, or **Admin** workspace.
2. **Manage Medications:** Add medicines manually in **My Medicines** or upload a prescription in **Prescriptions (AI OCR)** to auto-extract and import dosages.
3. **Track Reminders & Refills:** Log doses as *Taken*, *Missed*, or *Snooze*, monitor stock depletion in **Refill Forecast Engine**, and export reports from **Safety, SOS & Care Plans** or **Analytics & Reports**.
4. **Caregiver & Admin Oversight:** Caregivers monitor assigned patients' adherence and alerts; Admins manage users, role assignments, and notification settings.

---

## Deploy on Vercel

1. Push this repository to GitHub and import it into [Vercel](https://vercel.com/).
2. Vercel automatically detects `vercel.json` (Vite frontend + FastAPI serverless backend).
3. Connect a PostgreSQL database (such as **Neon** from Vercel Storage/Integrations) so `DATABASE_URL` or `POSTGRES_URL` is configured in Project **Environment Variables**.
4. *(Optional)* Set `SECRET_KEY`, `GOOGLE_CLIENT_ID`, `GEMINI_API_KEY`, or `OPENAI_API_KEY` in Vercel Environment Variables and redeploy.
