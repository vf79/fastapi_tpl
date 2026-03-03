"""Ponto de entrada da aplicacao FastAPI."""

import uvicorn
from fastapi import FastAPI

from src.auth.auth_router import router as auth_router
from src.avisos.avisos_router import router as avisos_router
from src.default.default_router import router as default_router
from src.tarefas.tarefas_router import router as tarefas_router

app = FastAPI()

app.include_router(default_router)
app.include_router(auth_router)
app.include_router(avisos_router)
app.include_router(tarefas_router)


def start():
    """Inicia o servidor de desenvolvimento com recarregamento automatico."""
    uvicorn.run("src.default.main:app", host="0.0.0.0", port=8000, reload=True)
