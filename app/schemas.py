from pydantic import BaseModel, EmailStr
from typing import List

# Schema para criação de um novo usuário (dados que entram)
class UsuarioCreate(BaseModel):
    nome: str
    email: EmailStr
    cargo: str

# Schema para resposta da API (dados que saem, incluindo o ID gerado pelo banco)
class UsuarioResponse(BaseModel):
    id: int
    nome: str
    email: str
    cargo: str

    class Config:
        from_attributes = True
        
# Novo schema para retornar o resumo da automação em lote
class RelatorioImportacao(BaseModel):
    total_recebido: int
    inseridos_com_sucesso: int
    ignorados_duplicados: int
    detalhes_ignorados: List[str]