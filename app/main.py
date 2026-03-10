from fastapi import FastAPI
from sqlalchemy.exc import OperationalError
import time

from app.database import engine, Base
from app.routers import auth_router

# retry para esperar o banco subir
for i in range(10):
    try:
        Base.metadata.create_all(bind=engine)
        print("Banco conectado com sucesso.")
        break
    except OperationalError:
        print("Banco ainda não está pronto. Tentando novamente...")
        time.sleep(3)

app = FastAPI()

app.include_router(auth_router.router)
