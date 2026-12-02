# app/main.py

from fastapi import FastAPI
from app.api.v1.api import api_router # Importa o router principal da v1

# Configurações do projeto
from app.core.config import settings

# Inicialização da aplicação FastAPI
# O título e a descrição são cruciais para a documentação automática (Swagger UI/OpenAPI)
app = FastAPI(
    title="API Bancária | DIO",
    description="Desafio DIO: Criando API Bancária Assíncrona com FastAPIAPI RESTful para operações bancárias de depósitos, saques e extrato, utilizando o PostgreSQL e Autenticação JWT.",
    version="1.0.1",
    openapi_url="/openapi.json", # URL onde a especificação OpenAPI JSON será servida
    docs_url="/docs", # URL para a interface Swagger UI
    redoc_url="/redoc", # URL para a interface ReDoc
)

# Inclui o router principal da API (Versão 1)
# Todos os endpoints da v1 começarão com /api/v1
app.include_router(api_router, prefix=settings.API_V1_STR)

# Definindo um endpoint raiz para verificar o status da API
@app.get("/", tags=["status"])
async def read_root():
    """Retorna uma mensagem de status para indicar que a API está rodando."""
    return {"message": "API Bancária Assíncrona com FastAPI está Online! Acesse http://localhost:8000/docs."}
