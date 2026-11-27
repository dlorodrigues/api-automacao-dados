from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Nome do arquivo do banco de dados SQLite que será gerado automaticamente
SQLALCHEMY_DATABASE_URL = "sqlite:///./dados.db"

# Cria o motor de conexão do SQLAlchemy (específico para SQLite)
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# Cria a sessão para transações com o banco
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para declararmos nossos modelos de tabelas
Base = declarative_base()

# Função para obter a sessão do banco nas rotas
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()