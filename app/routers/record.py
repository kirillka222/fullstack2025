from fastapi import APIRouter, HTTPException

from app.schemas.spend import CreateRecord
from app.utils.record import get_all_record, get_record_id, delete_record_id, change_record
from app.utils.spend import check_category, create_spend, get_all_spend, get_spend_id, delete_spend_id, change_spend, \
    get_dep_info

router = APIRouter(tags=["record"])


@router.post("/record", summary="Добавить доход")
def add_record(record: CreateRecord):
    if not check_category(record.category):
        raise HTTPException(status_code=404, detail="Категория не найдена")
    create_spend(record)


@router.get("/record", summary="Получить доход")
def get_record():
    record = get_all_record()
    return record


@router.get("/record/{record_id}", summary="Получить один доход")
def get_record_by_id(record_id: int):
    record = get_record_id(record_id)
    return record


@router.delete("/record/{record_id}", summary="Удалить доход")
def delete_record_by_id(record_id: int):
    delete_record_id(record_id)


@router.put("/record/{record_id}", summary="Изменить доход")
def change_record_by_id(record_id: int):
    return change_record(record_id)


@router.get("/deposit")
def get_dep(quant: float, percent: float):
    return get_dep_info(quant, percent)

