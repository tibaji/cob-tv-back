# COB.TV — Backend

API REST construída com FastAPI + SQLite para o projeto COB.TV (Central Online Ballroom).

## Tecnologias

- Python 3.14
- FastAPI
- SQLModel + SQLite
- JWT (autenticação)
- Uvicorn

## Como rodar

1. Clone o repositório
2. Instale as dependências:
   pip install fastapi uvicorn sqlmodel python-jose passlib bcrypt python-dotenv
3. Crie um arquivo `.env` com:
   SECRET_KEY=sua-chave-secreta
   DATABASE_URL=sqlite:///./cob.db
4. Suba o servidor:
   python -m uvicorn main:app --reload
5. Acesse a documentação em http://127.0.0.1:8000/docs

## Endpoints

- GET /tarefas — lista todos os vídeos
- GET /tarefas/{id} — busca por id
- POST /tarefas — cria novo vídeo
- DELETE /tarefas/{id} — deleta vídeo
- POST /login — autenticação, retorna JWT
- GET /me — retorna usuário autenticado