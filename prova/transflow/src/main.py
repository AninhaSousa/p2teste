from fastapi import FastAPI
from src.models.corrida_model import Corrida
from src.database.mongo_client import insert_corrida, get_all_corridas, get_corridas_by_pagamento
from src.database.redis_client import get_saldo
from src.producer import publish_corrida_finalizada
import uuid

app = FastAPI(title="TransFlow API")

@app.post("/corridas")
async def cadastrar_corrida(corrida: Corrida):
    corrida.id = str(uuid.uuid4())
    corrida_id = await insert_corrida(corrida)
    await publish_corrida_finalizada(corrida)
    return {"message": "Corrida cadastrada", "id": corrida_id}

@app.get("/corridas")
async def listar_corridas():
    return await get_all_corridas()

@app.get("/corridas/{forma_pagamento}")
async def filtrar_corridas(forma_pagamento: str):
    return await get_corridas_by_pagamento(forma_pagamento)

@app.get("/saldo/{motorista}")
async def obter_saldo(motorista: str):
    saldo = get_saldo(motorista)
    return {"motorista": motorista, "saldo": saldo}
