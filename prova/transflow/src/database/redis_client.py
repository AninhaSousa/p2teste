import redis
import os

REDIS_HOST = os.getenv("REDIS_HOST", "redis")

r = redis.Redis(host=REDIS_HOST, port=6379, decode_responses=True)

def atualizar_saldo(motorista, valor):
    r.incrbyfloat(f"saldo:{motorista}", valor)

def get_saldo(motorista):
    return r.get(f"saldo:{motorista}") or 0
