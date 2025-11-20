from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Verificação de segurança
if not DATABASE_URL:
    raise ValueError("DATABASE_URL não está definida nas variáveis de ambiente.")

engine = create_async_engine(DATABASE_URL, echo=True) # echo=True ajuda a ver o SQL no terminal

AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)

class Base(DeclarativeBase):
    pass

async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()