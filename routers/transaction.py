from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
import model, database, schemas, oauth2
from typing import List

router = APIRouter(tags=["Transaction History"])

@router.get("/transaction-history", response_model=List[schemas.TransactionOut])
def tranHistory(current_user = Depends(oauth2.get_current_user), db:Session = Depends(database.get_db)):
    return current_user.wallet.transactions