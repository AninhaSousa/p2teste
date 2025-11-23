from faststream import FastStream
from faststream.rabbit import RabbitBroker
from src.database.redis_client import atualizar_saldo
from src.database.mongo_client import insert_corrida
from src.models.corrida_model import Corrida
import os

RABBITMQ_URL = os.getenv("RABBITMQ_URL", "amqp://guest:guest@rabbitmq:5672/")

broker = RabbitBroker(RABBITMQ_URL)
app = FastStream(broker)

@broker.subscriber("corrida_finalizada")
async def processar_corrida(payload: dict):
    corrida = Corrida(**payload)
    atualizar_saldo(corrida.motorista, corrida.valor)
