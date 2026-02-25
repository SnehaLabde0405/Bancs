from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import engine, SessionLocal
import models

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Mini BaNCS Core Banking Service")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/customers")
def create_customer(name: str, email: str, db: Session = Depends(get_db)):
    customer = models.Customer(name=name, email=email)
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer


@app.post("/policies")
def create_policy(policy_number: str, premium_amount: int, customer_id: int, db: Session = Depends(get_db)):
    policy = models.Policy(
        policy_number=policy_number,
        premium_amount=premium_amount,
        customer_id=customer_id
    )
    db.add(policy)
    db.commit()
    db.refresh(policy)
    return policy


@app.get("/customers")
def get_customers(db: Session = Depends(get_db)):
    return db.query(models.Customer).all()