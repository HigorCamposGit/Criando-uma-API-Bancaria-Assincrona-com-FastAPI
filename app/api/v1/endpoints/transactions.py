from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies import get_current_user
from app.core.database import get_db
from app.crud.transaction import transaction_crud
from app.db.models import User
from app.schemas.transaction import Statement, TransactionCreate, TransactionOut

router = APIRouter()


@router.post("/process", response_model=TransactionOut)
async def process_transaction(
    transaction_in: TransactionCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await transaction_crud.process_transaction(
        db=db,
        user_id=current_user.id,
        transaction_in=transaction_in,
    )


@router.get("/statement", response_model=Statement)
async def get_statement(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await transaction_crud.get_statement(db=db, user_id=current_user.id)