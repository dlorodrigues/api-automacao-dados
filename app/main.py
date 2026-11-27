from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app import models, schemas
from app.database import engine, get_db

# Cria as tabelas no banco de dados SQLite automaticamente se ainda não existirem
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Automação e Gestão de Dados",
    description="API integrada com banco de dados relacional (SQLite + SQLAlchemy) para persistência de registros.",
    version="1.0.0"
)

@app.get("/", tags=["Status"])
def verificar_status():
    return {
        "status": "online",
        "banco_de_dados": "SQLite conectado",
        "mensagem": "API de Automação de Dados operando normalmente."
    }

@app.post("/usuarios", response_model=schemas.UsuarioResponse, status_code=status.HTTP_201_CREATED, tags=["Usuários"])
def criar_usuario(usuario: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    # Verifica se o e-mail já está cadastrado no banco
    usuario_existente = db.query(models.UsuarioModel).filter(models.UsuarioModel.email == usuario.email).first()
    if usuario_existente:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Este e-mail já está cadastrado no sistema."
        )
    
    # Cria o novo registro e salva no SQLite
    novo_usuario = models.UsuarioModel(
        nome=usuario.nome,
        email=usuario.email,
        cargo=usuario.cargo
    )
    db.add(novo_usuario)
    db.commit()
    db.refresh(novo_usuario)
    return novo_usuario

@app.get("/usuarios", response_model=List[schemas.UsuarioResponse], tags=["Usuários"])
def listar_usuarios(db: Session = Depends(get_db)):
    return db.query(models.UsuarioModel).all()