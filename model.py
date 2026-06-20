from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Identity, Numeric, ForeignKey, TIMESTAMP
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

Base = declarative_base()

class Wallet(Base):
    __tablename__ = "Wallet"
    id = Column(Integer,primary_key =True)
    balance = Column(Numeric(8,2), default=0.00)
    user_id = Column(Integer, ForeignKey("Users.UID"), unique=True)
    user = relationship("Users", back_populates="wallet")
    transactions = relationship("Transaction", back_populates="wallet")

class Users(Base):
    __tablename__ = "Users"
    UID = Column(Integer, Identity(start=101), primary_key=True )
    Name = Column(String, nullable=False)
    Age = Column(Integer, nullable=False)
    Pin = Column(String, nullable=False)
    Contact = Column(String, unique=True, nullable=False)
    wallet = relationship("Wallet", back_populates="user", uselist=False)

class Transaction(Base):
    __tablename__ = "TransactionHistory"
    s_no = Column(Integer, Identity(1), primary_key=True)
    amt = Column(Numeric(8,2), default=0.00)
    tran_time = Column(TIMESTAMP(timezone=True),nullable=False, server_default=func.now())
    w_id = Column(Integer, ForeignKey("Wallet.id"))
    type = Column(String)
    wallet = relationship("Wallet", back_populates="transactions")
    
