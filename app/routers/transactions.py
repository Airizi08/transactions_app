from typing import Optional, List
from fastapi import FastAPI, Response, status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from app import models, schemas, oauth2
from app.database import get_db
from app.oauth2 import oauth2_scheme, get_current_user
from sqlalchemy import func, and_

router = APIRouter(
    prefix = "/transactions",
    tags=['Transactions']
)

@router.get("/", response_model=List[schemas.TransactionOut])

def get_transactions(db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user), search: Optional[str] = ""):

    results = db.query(models.Transactions).filter(and_(models.Category.category_name.contains(search), models.Transactions.user_id == current_user.id)).all()
    #print(results)
    return results

@router.get("/{id}", response_model=schemas.TransactionOut)
def get_post(id: int, response: Response,db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):

    transaction = db.query(models.Transactions).filter(models.Transactions.id == id).first()

    if not transaction:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Transaction not found")

    return transaction


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.TransactionOut)
def create_transaction(category: schemas.TransactionCreate, db:Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    new_transaction = models.Category(user_id = current_user.id, **category.dict())
    db.add(new_transaction)
    db.commit()
    db.refresh(new_transaction)

    return new_transaction

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_transaction(id: int, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):

    transaction_query = db.query(models.Transactions).filter(models.Transactions.id == id)
    transaction = transaction_query.first()
    if transaction == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Transaction not found")

    if transaction.user_id != current_user.id:
        raise HTTPException(status_code= status.HTTP_403_FORBIDDEN, detail = "Not authorized")

    transaction.delete(synchronize_session=False)
    db.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)



@router.put("/{id}")
def update_transaction(id: int, updated_post: schemas.TransactionCreate, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):

    transaction_query = db.query(models.Transactions).filter(models.Transactions.id == id)

    transaction = transaction_query.first()

    if transaction == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Transaction not found")

    if transaction.owner_id != current_user.id:
        raise HTTPException(status_code= status.HTTP_403_FORBIDDEN, detail = "Not authorized")

    transaction_query.update(updated_post.dict(), synchronize_session = False)

    db.commit()

    return transaction_query.first()


