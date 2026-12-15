import os
from typing import List
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Numeric
from sqlalchemy.orm import declarative_base, sessionmaker, Session

# Database configuration (defaults match docker-compose Postgres service 'fin_postgres_db')
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@fin_postgres_db:5432/financial_db",
)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


# SQLAlchemy Model
class TransactionDB(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    description = Column(String(255), nullable=False)
    type = Column(String(50), nullable=False)  # e.g., "Income" / "Expense" or "வரவு" / "செலவு"
    amount = Column(Numeric(12, 2), nullable=False)


# Pydantic Schemas
class TransactionCreate(BaseModel):
    description: str
    type: str
    amount: float


class TransactionResponse(BaseModel):
    id: int
    description: str
    type: str
    amount: float

    class Config:
        from_attributes = True


app = FastAPI(title="Financial Management System API")

# Enable CORS so the frontend can communicate cleanly with the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


@app.get("/")
@app.get("/health")
@app.get("/api/health")
def health_check():
    return {"status": "connected", "message": "Backend is running"}


@app.get("/transactions", response_model=List[TransactionResponse])
@app.get("/api/transactions", response_model=List[TransactionResponse])
def get_transactions(db: Session = Depends(get_db)):
    return db.query(TransactionDB).order_by(TransactionDB.id.desc()).all()


@app.post("/transactions", response_model=TransactionResponse, status_code=201)
@app.post("/api/transactions", response_model=TransactionResponse, status_code=201)
def create_transaction(transaction: TransactionCreate, db: Session = Depends(get_db)):
    db_item = TransactionDB(
        description=transaction.description,
        type=transaction.type,
        amount=transaction.amount,
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

