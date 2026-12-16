from wsgiref.simple_server import server_version

from sqlalchemy import Column, Integer, String, Boolean, TIMESTAMP, ForeignKey, NUMERIC, Date, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql.expression import text
from app.database import Base

class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    username = Column(String, nullable=False, unique=True)
    created_at = Column(TIMESTAMP, nullable=False)

class Category(Base):
    __tablename__ = "categories"

    category_id = Column(Integer, primary_key=True, nullable=False)
    category_name = Column(String(50), nullable=False)
    user_id = Column(Integer, ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)

class Transactions(Base):
    __tablename__ = "transactions"

    transaction_id = Column(Integer, primary_key=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    category_id = Column(String(50), ForeignKey("categories.category_id", ondelete="SET NULL"), nullable=False)
    amount = Column(NUMERIC, nullable=False)
    date = Column(Date, nullable=False, server_default=text('now()'))
    is_expense = Column(Boolean, nullable=False, server_default='TRUE')

