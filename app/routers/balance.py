from fastapi import APIRouter

from app.utils.balance import get_user_balance

router = APIRouter(tags=["balance"])


@router.get("/balance")
def get_balance():
    return get_user_balance()
