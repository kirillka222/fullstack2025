from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm
from app.schemas.user import CreateUser
from app.utils.auth import get_user_by_login, create_new_user, validate_password, create_token

router = APIRouter(tags=["auth"])


@router.post("/register")
def create_user(user: CreateUser):
    if get_user_by_login(user.login):
        raise HTTPException(status_code=409, detail="Пользователь существует")
    new_user = create_new_user(user)
    return new_user


@router.post("/token")
def create_access_token(user: OAuth2PasswordRequestForm = Depends()):
    user_db = get_user_by_login(user.username)
    if not user_db:
        raise HTTPException(status_code=404, detail="Пользователь не существует")

    if not validate_password(user_db, user.password):
        raise HTTPException(status_code=400, detail="Неверные данные")

    token = create_token(user)
    return token
