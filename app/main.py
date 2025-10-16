from fastapi import FastAPI
from app.routers.spend import router as spend_router
from app.routers.record import router as record_router
from app.routers.balance import router as balance_router
from app.routers.auth import router as auth_router



app = FastAPI()
app.include_router(spend_router)
app.include_router(record_router)
app.include_router(balance_router)
app.include_router(auth_router)

