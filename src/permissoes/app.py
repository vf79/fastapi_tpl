from fastapi import FastAPI, HTTPException, status

from permissoes.config import get_settings

settings = get_settings()

app = FastAPI(
    title="Sistema de Gerenciamento de Permissões", debug=settings.DEBUG
)


@app.get("/")
async def read_root():
    return {"message": "Bem-vindo ao Sistema de Gerenciamento de Permissões"}


@app.get("/erro_interno")
async def read_erro_interno():
    raise HTTPException(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail = "Erro no servidor, contate o administrador do serviço."
    )
