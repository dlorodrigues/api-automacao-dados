# ⚙️ API de Automação e Persistência de Dados (SQL + FastAPI)

API desenvolvida em Python para automatizar a ingestão, validação e consulta de registros em banco de dados relacional. O projeto demonstra a transição de armazenamento em memória para persistência real utilizando ORM (**SQLAlchemy**) e banco **SQLite**, com foco em integridade de dados e processamento em lote.

## 🚀 Funcionalidades Principais

- **Persistência Relacional:** Modelagem de tabelas e transações seguras com SQLAlchemy e SQLite.
- **Ingestão Automatizada em Lote (`Batch Import`):** Endpoint dedicado para processar múltiplos registros simultaneamente, ignorando duplicatas de e-mail sem interromper a execução e retornando um relatório detalhado da operação.
- **Consultas Filtradas via SQL:** Busca dinâmica de usuários por cargo utilizando filtros SQL *case-insensitive* (`ILIKE`).
- **Validação Estrita:** Uso de Pydantic (`EmailStr` e schemas dedicados) para garantir que apenas dados válidos entrem no banco.

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **FastAPI** (Framework web de alta performance)
- **SQLAlchemy** (ORM para mapeamento objeto-relacional)
- **SQLite** (Banco de dados relacional)
- **Pydantic** (Validação e serialização de dados)
- **Uvicorn** (Servidor ASGI)

## 📂 Estrutura do Projeto

```text
api-automacao-dados/
├── app/
│   ├── database.py   # Configuração da engine e sessão do SQLite
│   ├── main.py       # Rotas da API e regras de negócio/automação
│   ├── models.py     # Modelos das tabelas do banco de dados
│   └── schemas.py    # Schemas Pydantic de entrada, saída e relatórios
├── .gitignore
├── requirements.txt
└── README.md

## ▶️ Como Executar Localmente

Clone o repositório:

Bash
git clone [https://github.com/dlorodrigues/api-automacao-dados]
cd api-automacao-dados
Crie e ative o ambiente virtual:

Bash
python -m venv venv
source venv/Scripts/activate  # No Windows (Git Bash)
Instale as dependências:

Bash
pip install -r requirements.txt
Inicie o servidor:

Bash
uvicorn app.main:app --reload
Acesse a documentação interativa (Swagger):
Abra o navegador em http://127.0.0.1:8000/docs para testar todas as rotas.


---