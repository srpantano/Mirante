# AI Code Reviewer Agent

Este projeto implementa um Agente de Revisão de Código Inteligente utilizando **CrewAI** para a lógica de raciocínio, **FastAPI** para exposição dos serviços e **PostgreSQL** para persistência.

O agente utiliza a infraestrutura da **Groq** (Llama 3.3) para inferência de alta velocidade e baixo custo.

## Funcionalidades

- **Code Analysis Agent**: Analisa trechos de código Python buscando bugs, melhorias de performance e Clean Code.
- **Engine**: Llama 3.3-70b-versatile (via Groq).
- **API REST**: Endpoints assíncronos com FastAPI.
- **Histórico**: Persistência automática de todas as análises em banco relacional.

## Stack Tecnológica

- **Python 3.11+**
- **Gerenciador**: `uv` (com build backend `hatchling`)
- **Framework Web**: FastAPI + Uvicorn
- **Agentes**: CrewAI + LiteLLM
- **Banco de Dados**: PostgreSQL (AsyncPG + SQLAlchemy)
- **LLM**: Groq (Llama 3.3)

## Pré-requisitos

1. Python 3.11 ou superior.
2. [uv](https://github.com/astral-sh/uv) instalado.
3. Docker (para rodar o banco de dados).
4. Chave de API da [Groq](https://console.groq.com/).

## Configuração Passo a Passo

### 1. Configurar Variáveis de Ambiente

Crie um arquivo `.env` na raiz do projeto:

```bash
cp .env.example .env