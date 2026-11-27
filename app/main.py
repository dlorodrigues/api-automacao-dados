from fastapi import FastAPI, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app import models, schemas
from app.database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Automação e Gestão de Dados",
    description="API integrada com SQLite e SQLAlchemy para persistência, filtros SQL e importação automatizada em lote.",
    version="1.1.0"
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
    usuario_existente = db.query(models.UsuarioModel).filter(models.UsuarioModel.email == usuario.email).first()
    if usuario_existente:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Este e-mail já está cadastrado no sistema."
        )
    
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
def listar_usuarios(
    cargo: Optional[str] = Query(None, description="Filtrar usuários por cargo (ex: Desenvolvedor)"),
    db: Session = Depends(get_db)
):
    query = db.query(models.UsuarioModel)
    if cargo:
        # Filtro SQL case-insensitive usando ilike
        query = query.filter(models.UsuarioModel.cargo.ilike(f"%{cargo}%"))
    return query.all()

@app.post("/usuarios/importar-lote", response_model=schemas.RelatorioImportacao, tags=["Automação"])
def importar_usuarios_em_lote(usuarios: List[schemas.UsuarioCreate], db: Session = Depends(get_db)):
    inseridos = 0
    ignorados = []

    for item in usuarios:
        existe = db.query(models.UsuarioModel).filter(models.UsuarioModel.email == item.email).first()
        if existe:
            ignorados.append(f"{item.email} (já cadastrado)")
            continue
        
        novo = models.UsuarioModel(
            nome=item.nome,
            email=item.email,
            cargo=item.cargo
        )
        db.add(novo)
        inseridos += 1

    # Salva todos os novos registros válidos de uma única vez no banco
    db.commit()

    return {
        "total_recebido": len(usuarios),
        "inseridos_com_sucesso": inseridos,
        "ignorados_duplicados": len(ignorados),
        "detalhes_ignorados": ignorados
    }