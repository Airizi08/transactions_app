from typing import Optional, List
from fastapi import FastAPI, Response, status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from app import models, schemas, oauth2
from app.database import get_db
"""from app.oauth2 import oauth2_scheme, get_current_user"""
from sqlalchemy import func, and_

router = APIRouter(
    prefix = "/categories",
    tags=['Categories']
)

@router.get("/", response_model=List[schemas.CategoryOut])
def get_categories(db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user), limit: int = 10, skip: int = 0, search: Optional[str] = ""):

    results = db.query(models.Category).filter(and_(models.Category.category_name.contains(search),
                                               models.Category.user_id == current_user.id)).limit(limit).offset(skip).all()
    #print(results)
    return results

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.Category)
def create_category(post: schemas.CategoryCreate, db: Session = Depends(get_db),
                 current_user: int = Depends(oauth2.get_current_user)):

    new_category = models.Category(user_id = current_user.id, **post.dict())
    db.add(new_category)
    db.commit()
    db.refresh(new_category)

    return new_category

@router.get("/{id}", response_model=schemas.CategoryOut)
def get_category(id: int, response: Response,db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):


    category = (db.query(models.Category).group_by(models.Category.id)).filter(and_(models.Category.id == id, models.Category.user_id == current_user.id)).first()
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")

    return category

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(id: int, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):

    category_query = db.query(models.Category).filter(models.Category.id == id)
    category = category_query.first()
    if category == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")

    if category.user_id != current_user.id:
        raise HTTPException(status_code= status.HTTP_403_FORBIDDEN, detail = "Not authorized")

    category.delete(synchronize_session=False)
    db.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)



@router.put("/{id}")
def update_category(id: int, updated_category: schemas.CategoryBase, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):

    category_query = db.query(models.Category).filter(models.Category.id == id)

    category = category_query.first()

    if category == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")

    if category.user_id != current_user.id:
        raise HTTPException(status_code= status.HTTP_403_FORBIDDEN, detail = "Not authorized")

    category_query.update(updated_category.dict(), synchronize_session = False)

    db.commit()

    return category_query.first()

