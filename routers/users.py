from fastapi import HTTPException, status, Depends, APIRouter
import schemas, database, model, utils, oauth2
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(tags=['User'])

@router.post("/login", response_model=schemas.Token)
def login_user(user: OAuth2PasswordRequestForm = Depends(), db:Session = Depends(database.get_db)):
    db_user = db.query(model.Users).filter(model.Users.Contact == user.username).first()
    if not db_user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid Credentials")
    if not utils.verify(user.password, db_user.Pin):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid Credentials")
    access_token = oauth2.create_token(data = {"user_id" : db_user.UID})
    return {"access_token" : access_token, "token_type" : "bearer"}

@router.get("/User", response_model=schemas.UserOut)
def get_user(current_user = Depends(oauth2.get_current_user)):
    return current_user

@router.post("/NewUser", response_model=schemas.UserOut, status_code=status.HTTP_201_CREATED)
def create_user(new_user : schemas.UserCreate, db:Session = Depends(database.get_db)):
    hash_pin = utils.Hash(new_user.Pin)
    new_user.Pin = hash_pin
    user = model.Users(**new_user.model_dump())
    db.add(user)
    db.commit()
    db.refresh(user)
    New_wallet = schemas.WalletCreate(user_id=user.UID)
    new_wallet = model.Wallet(**New_wallet.model_dump())
    db.add(new_wallet)
    db.commit()
    db.refresh(new_wallet)
    return user

@router.put("/Update", response_model=schemas.UserOut, status_code=status.HTTP_201_CREATED)
def update_user(updated_user : schemas.UserUpdate, current_user = Depends(oauth2.get_current_user),  db:Session = Depends(database.get_db)):
    current_user.Name = updated_user.Name
    current_user.Age = updated_user.Age
    db.commit()
    db.refresh(current_user)
    return current_user

@router.delete("/Delete", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(current_user = Depends(oauth2.get_current_user), db:Session = Depends(database.get_db)):
    db.delete(current_user)
    db.commit()

