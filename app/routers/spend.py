from fastapi import APIRouter, HTTPException

from app.schemas.spend import CreateSpend
from app.utils.spend import check_category, create_spend, get_all_spend, get_spend_id, delete_spend_id, change_spend

router = APIRouter(tags=["spend"])


@router.post("/spend", summary="Добавить трату")
def add_spend(spend: CreateSpend):
    if not check_category(spend.category):
        raise HTTPException(status_code=404, detail="Категория не найдена")
    create_spend(spend)


@router.get("/spend", summary="Получить трату")
def get_spend(spend: CreateSpend):
    spends = get_all_spend()
    return spends


@router.get("/spend/{spend_id}", summary="Получить одну трату")
def get_spend_by_id(spend_id: int):
    spend = get_spend_id(spend_id)
    return spend


@router.delete("/spend/{spend_id}", summary="Удалить трату")
def delete_spend_by_id(spend_id: int):
    delete_spend_id(spend_id)


@router.put("/spend/{spend_id}", summary="Изменить трату")
def change_spend_by_id(spend_id: int):
    return change_spend(spend_id)
