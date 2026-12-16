from pydantic import BaseModel, ConfigDict, EmailStr, conint
from datetime import datetime
from typing import Optional

class CategoryBase(BaseModel):
    category_name: str


class CategoryOut(CategoryBase):
    user_id: int
    category_id: int
    class ConfigDict:
        from_attributed = True


class CategoryCreate(CategoryBase):
    category_id: int
    pass

class Category(CategoryBase):
    pass
    class ConfigDict:
        from_attributed = True

class TransactionBase(BaseModel):
    amount: int
    is_expense: bool
    category: CategoryBase

class TransactionOut(TransactionBase):
    date: datetime
    user_id: int
    class ConfigDict:
        from_attributed = True

class TransactionCreate(TransactionBase):
    pass

class BalanceBase(BaseModel):
    amount: int
    user_id: int

class BalanceOut(BalanceBase):
    pass
    class ConfigDict:
        from_attributed = True

class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime
    class ConfigDict:
        from_attributed = True

class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime
    class ConfigDict:
        from_attributed = True

class UserCreate(BaseModel):
    email: EmailStr
    password: str

