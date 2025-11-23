from pydantic import BaseModel
from typing import Optional

class Corrida(BaseModel):
    id: Optional[str] = None
    motorista: str
    passageiro: str
    valor: float
    forma_pagamento: str
