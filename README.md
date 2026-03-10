Expense Tracker System
Overview

The Expense Tracker System is a full-stack web application that allows users to manage personal expenses, set monthly budgets, and analyze spending patterns.


Tech Stack

Backend: FastAPI (Python)
Database: SQLite
ORM: SQLAlchemy
Auth: JWT + bcrypt
Email Alerts: smtplib (Gmail SMTP)
Testing: pytest + postman
Frontend: HTML + Bootstrap + JavaScript


The system provides:
User authentication using JWT
Expense management (Add, Update, Delete, Filter)
Budget management per category
Monthly spending reports
Budget vs Expense comparison
Email alerts when spending exceeds thresholds
Dockerized backend deployment

Project Structure
expense-tracker/
│
├── app/
│   ├── main.py
│   ├── database.py
│   │
│   ├── models/
│   │   ├── user_model.py
│   │   ├── expense_model.py
│   │   └── budget_model.py
│   │
│   ├── schemas/
│   │   ├── user_schema.py
│   │   ├── expense_schema.py
│   │   └── budget_schema.py
│   │
│   ├── routes/
│   │   ├── auth_routes.py
│   │   ├── user_routes.py
│   │   ├── expense_routes.py
│   │   ├── budget_routes.py
│   │   └── report_routes.py
│   │
│   ├── services/
│   │   ├── auth_service.py
│   │   ├── expense_service.py
│   │   ├── budget_service.py
│   │   └── report_service.py
│   │
│   └── utils/
│       ├── jwt_handler.py
│       ├── security.py
│       ├── email_service.py
│       └── alert_manager.py
│
├── frontend/
│   ├── login.html
│   ├── dashboard.html
│   ├── budgets.html
│   ├── reports.html
│   ├── css/
│   └── js/
│
├── tests/
│   ├── test_auth.py
│   ├── test_expenses.py
│   └── test_validation.py
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── .gitignore


Project Setup
->Clone the Repository
git clone <repository-url>
cd expense-tracker


->Create Virtual Environment
python -m venv venv

->Activate environment
venv\Scripts\activate

->Install dependencies
pip install -r requirements.txt

-->Configure Environment Variables

Create a .env file in the root directory.

Example:
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password

->Start the server
uvicorn app.main:app --reload

->Open Swagger API documentation
http://localhost:8000/docs



RUNNING WITH DOCKER:
->Build and run container:
docker compose up --build

->Backend will run at:
http://localhost:8000

->Swagger documentation:
http://localhost:8000/docs


ACCESSING THE FRONTEND
Frontend files are located in the frontend folder.
Make sure the backend is running
Install Live Server extension in VS Code
Right click frontend/login.html → Open with Live Server

->Open the login page:
frontend/login.html

From there you can:
Register a user
Login
Add expenses
Manage budgets
View reports


Using JWT Authentication

Register user
POST /auth/register

Login
POST /auth/login

You will receive:
access_token

Authorize in Swagger
Click Authorize and paste:
Bearer <access_token>

Now protected endpoints can be accessed.



-->CHECKING THE DATABASE

The system uses SQLite database.

Database file:
expense_tracker.db
View Database in VS Code

Install extension:
SQLite Viewer

Steps:
Open VS Code
Locate expense_tracker.db
Right click → Open Database

View tables:
users
expenses
budgets
This allows verification of stored data.


-->TESTING THE APPLICATION

The application can be tested using Pytest, Swagger UI, or Postman.
1. Automated Tests (Pytest)

Run the tests:
pytest

Tests include:
User registration validation
Email format validation
Password validation
Expense creation

2. Testing with Swagger

Open:
http://localhost:8000/docs

Steps:
Register a user → /auth/register
Login → /auth/login
Copy the access_token

Click Authorize and enter:
Bearer <access_token>

Then test endpoints like:
POST /expenses
GET /expenses
POST /budgets
GET /reports/monthly
GET /reports/budget-comparison