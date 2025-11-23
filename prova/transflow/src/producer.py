from faststream.rabbit import RabbitBroker
from src.models.corrida_model import Corrida
import os

RABBITMQ_URL = os.getenv("RABBITMQ_URL", "amqp://guest:guest@rabbitmq:5672/")
broker = RabbitBroker(RABBITMQ_URL)

async def publish_corrida_finalizada(corrida: Corrida):
    await broker.publish(corrida.model_dump(), queue="corrida_finalizada")
