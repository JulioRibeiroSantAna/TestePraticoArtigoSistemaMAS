# server/main.py
from fastapi import FastAPI
import uvicorn
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from server.routes import router

app = FastAPI(title="Disaster Response MAS - Zero Trust APIs")

app.include_router(router, prefix="/api")

if __name__ == "__main__":
    print("\nIniciando Servidor Zero-Trust na porta 8000...")
    uvicorn.run("server.main:app", host="127.0.0.1", port=8000, log_level="warning")