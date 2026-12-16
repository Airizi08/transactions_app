from typing import Optional, List
from fastapi import FastAPI, Response, status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from app import models, schemas, oauth2
from app.database import get_db
"""from app.oauth2 import oauth2_scheme, get_current_user"""
from sqlalchemy import func, and_, case, Null

router = APIRouter(
    prefix = "/balance",
    tags=['Balance']
)

@router.get("/", response_model=schemas.BalanceOut)
def get_balance(db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    balance_query = db.query(func.coalesce(func.sum(case((models.Transactions.is_expense == False,
    models.Transactions.amount), else_=models.Transactions.amount * -1)), 0)).filter(models.Transactions.user_id == current_user.id)
    balance = balance_query.scalar()
    return balance