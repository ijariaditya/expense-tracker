from fastapi import FastAPI
from app.database import engine, Base
from fastapi.middleware.cors import CORSMiddleware

# import models so SQLAlchemy knows about them before creating tables
from app.models import expense_model,budget_model,user_model

from app.routes import expense_routes,budget_routes,report_routes,auth_routes
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Expense Tracker")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(auth_routes.router)
app.include_router(budget_routes.router)
app.include_router(expense_routes.router)
app.include_router(report_routes.router)


@app.get("/")
def root():
    return {"message": "Expense Tracker API is running"}
