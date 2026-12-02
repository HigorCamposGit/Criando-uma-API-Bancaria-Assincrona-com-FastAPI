from datetime import datetime
from decimal import Decimal
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


class TransactionCreate(BaseModel):
    """Dados de entrada para registrar depósito ou saque."""

    # Exige valor estritamente positivo com até 2 casas decimais
    amount: Decimal = Field(gt=Decimal("0.00"), max_digits=10, decimal_places=2, examples=[Decimal("100.50")])
    # Restringe a operação aos tipos suportados pela API
    type: Literal["DEPOSIT", "WITHDRAW"] = Field(examples=["DEPOSIT"])


class TransactionOut(BaseModel):
    """Representação de uma transação retornada pela API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    account_id: int
    # Positivo para crédito (depósito) e negativo para débito (saque)
    amount: Decimal
    type: Literal["DEPOSIT", "WITHDRAW"]
    timestamp: datetime


class Statement(BaseModel):
    """Extrato da conta com saldo atual e histórico de movimentações."""

    account_id: int
    current_balance: Decimal
    transactions: list[TransactionOut]