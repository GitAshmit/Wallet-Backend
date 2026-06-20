from fastapi import FastAPI
from routers import users, transaction, wallet

app = FastAPI()
app.include_router(users.router)
app.include_router(transaction.router)
app.include_router(wallet.router)