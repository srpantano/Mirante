from fastapi import FastAPI, HTTPException, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from contextlib import asynccontextmanager

from src.database import get_db, engine, Base
from src.models import AnalysisHistory
from src.schemas import CodeSnippetRequest, AnalysisResponse
from src.crew_engine import CodeReviewerEngine

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(
    title="AI Code Reviewer Agent",
    description="API para análise de código Python utilizando Agentes CrewAI",
    version="1.0.0",
    lifespan=lifespan
)

crew_engine = CodeReviewerEngine()

@app.get("/health", status_code=status.HTTP_200_OK)
async def health_check():
    """Retorna o status operacional da API."""
    return {"status": "ok"}

@app.post("/analyze-code", response_model=AnalysisResponse, status_code=status.HTTP_201_CREATED)
async def analyze_code(
    request: CodeSnippetRequest, 
    db: AsyncSession = Depends(get_db)
):
    """
    Recebe um trecho de código, executa a análise via Agente CrewAI 
    e persiste o resultado no banco de dados.
    """
    if not request.code.strip():
        raise HTTPException(status_code=400, detail="O trecho de código não pode estar vazio.")

    try:
        # 1. Executar o Agente (Simulação de orquestração)
        # Nota: Em produção, isso deveria ser enviado para uma fila (Celery/RabbitMQ)
        # pois a inferência de LLM é lenta (blocking operation).
        analysis_result = crew_engine.analyze(request.code)

        # 2. Persistir no Banco de Dados
        db_entry = AnalysisHistory(
            code_snippet=request.code,
            suggestions=analysis_result
        )
        
        db.add(db_entry)
        await db.commit()
        await db.refresh(db_entry)

        return db_entry

    except Exception as e:
        await db.rollback()
        # Logar o erro real no servidor e retornar mensagem genérica
        print(f"Erro na análise: {e}") 
        raise HTTPException(status_code=500, detail="Falha interna ao processar a análise do agente.")