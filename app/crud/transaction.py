from decimal import Decimal
from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Account, Transaction
from app.schemas.transaction import Statement, TransactionCreate


class CRUDTransaction:
    """Operações de persistência e regras de movimentação financeira."""

    async def create_transaction(
        self,
        db: AsyncSession,
        transaction_in: TransactionCreate,
        account_id: int,
    ) -> Transaction:
        stmt = select(Account).where(Account.id == account_id).with_for_update()
        result = await db.execute(stmt)
        account = result.scalar_one_or_none()

        if account is None:
            raise HTTPException(status_code=404, detail="Conta não encontrada.")

        amount = Decimal(str(transaction_in.amount))
        if amount <= Decimal("0.00"):
            raise HTTPException(status_code=400, detail="O valor da transação deve ser positivo.")

        current_balance = Decimal(str(account.balance))

        if transaction_in.type == "WITHDRAW":
            if current_balance < amount:
                raise HTTPException(status_code=400, detail="Saldo insuficiente para realizar o saque.")
            new_balance = current_balance - amount
            signed_amount = -amount
        else:
            new_balance = current_balance + amount
            signed_amount = amount

        account.balance = float(new_balance)

        db_transaction = Transaction(
            account_id=account_id,
            amount=float(signed_amount),
            type=transaction_in.type,
        )

        db.add(db_transaction)
        await db.commit()
        await db.refresh(db_transaction)
        return db_transaction

    async def process_transaction(
        self,
        db: AsyncSession,
        user_id: int,
        transaction_in: TransactionCreate,
    ) -> Transaction:
        result = await db.execute(select(Account).where(Account.user_id == user_id))
        account = result.scalar_one_or_none()

        if account is None:
            raise HTTPException(status_code=404, detail="Conta não encontrada para o usuário.")

        return await self.create_transaction(
            db=db,
            transaction_in=transaction_in,
            account_id=account.id,
        )

    async def get_statement(
        self,
        db: AsyncSession,
        user_id: int,
    ) -> Statement:
        result = await db.execute(select(Account).where(Account.user_id == user_id))
        account = result.scalar_one_or_none()

        if account is None:
            raise HTTPException(status_code=404, detail="Conta não encontrada para o usuário.")

        tx_result = await db.execute(
            select(Transaction)
            .where(Transaction.account_id == account.id)
            .order_by(Transaction.timestamp.desc(), Transaction.id.desc())
        )
        transactions = list(tx_result.scalars().all())

        return Statement(
            account_id=account.id,
            current_balance=Decimal(str(account.balance)),
            transactions=transactions,
        )


transaction_crud = CRUDTransaction()
