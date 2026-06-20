from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
import model, database, schemas, oauth2

router = APIRouter(tags=['Wallet'])

@router.put("/pay", response_model=schemas.TransactionOut, status_code=status.HTTP_201_CREATED)
def wallet_pay(transaction : schemas.TransactionCreate , current_user = Depends(oauth2.get_current_user), db:Session = Depends(database.get_db)):
    if transaction.amt > current_user.wallet.balance :
        raise HTTPException(status_code=status.HTTP_402_PAYMENT_REQUIRED, detail=f"Current Balance is lower then request amount of {transaction.amt}")
    current_user.wallet.balance -= transaction.amt
    new_transaction = model.Transaction(amt= transaction.amt, w_id= current_user.wallet.id, type = "Debit")
    db.add(new_transaction)
    db.commit()
    db.refresh(new_transaction)
    db.refresh(current_user)
    return new_transaction

@router.put("/top-up", response_model=schemas.TransactionOut, status_code=status.HTTP_201_CREATED)
def top_up(transaction : schemas.TransactionCreate, current_user = Depends(oauth2.get_current_user), db : Session = Depends(database.get_db)):
    current_user.wallet.balance += transaction.amt
    new_transaction = model.Transaction(amt = transaction.amt, w_id = current_user.wallet.id, type = "Credit")
    db.add(new_transaction)
    db.commit()
    db.refresh(new_transaction)
    return new_transaction

    