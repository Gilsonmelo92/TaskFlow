import pytest
from sqlalchemy import text 
from sqlalchemy.exc import IntegrityError
from app.database.models import Tarefa


def test_tarefa_nao_permite_titulo_null(db):
   # Verifica se a coluna titulo rejeita valores NULL.
    tarefa = Tarefa(titulo= None, concluida=False)

    db.add(tarefa)

    with pytest.raises(IntegrityError):
        db.commit()
    # Reverte a transação após a falha.
    db.rollback()

def test_tarefa_nao_permite_concluida_null(db):
    # Verifica diretamente a constraint da base de dados.
    with pytest.raises(IntegrityError):
        db.execute(
            text("""
                INSERT INTO tarefas (titulo, concluida)
                VALUES (:titulo, NULL)
            """),
            {"titulo": "Estudar SQLAlchemy"}
        )
        db.commit()

    db.rollback()


def test_tarefa_default_concluida_false(db):
    # Verifica o valor padrão aplicado pelo SQLAlchemy.
    tarefa = Tarefa(titulo="Testar valor padrão")

    db.add(tarefa)
    db.commit()
    db.refresh(tarefa) # Atualiza o objeto com os valores guardados na base de dados.

    assert tarefa.concluida is False


def test_tarefa_server_default_concluida_false(db):
    # Verifica o valor padrão aplicado diretamente pelo banco.
    db.execute(
        text("""
            INSERT INTO tarefas (titulo)
            VALUES (:titulo)
        """),
        {"titulo": "Testar default do banco"}
    )
    db.commit()

    resultado = db.execute(
        text("""
            SELECT concluida
            FROM tarefas
            WHERE titulo = :titulo
        """),
        {"titulo": "Testar default do banco"}
    ).scalar_one()

    assert resultado == 0    