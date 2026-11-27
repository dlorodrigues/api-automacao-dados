from pydantic import BaseModel, EmailStr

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