from sqlalchemy import Column, Integer, String, Boolean, text
from app.database.database import Base


class Tarefa(Base):
    __tablename__ = "tarefas"

    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String(100),nullable=False)
    concluida = Column(Boolean, nullable=False, default=False, server_default=text("0"))



