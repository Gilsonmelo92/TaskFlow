# Imagem base com Python
FROM python:3.13-slim

# Diretório de trabalho dentro do container
WORKDIR /app

# Caminho do banco SQLite dentro do container
ENV DATABASE_URL=sqlite:////data/database.db

# Copia e instala as dependências
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o código da aplicação
COPY app/ ./app/

# Copia a configuração e as migrations do Alembic
COPY alembic.ini .
COPY migrations/ ./migrations/

# Documenta a porta usada pela API
EXPOSE 8000

# Executa as migrations antes de iniciar a API
CMD ["sh", "-c", "python -m alembic upgrade head && exec uvicorn app.main:app --host 0.0.0.0 --port 8000"]
