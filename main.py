from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import SQLModel, Field, Session, select
from typing import Optional
from database import engine, get_session, criar_tabelas
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from auth import hash_senha, verificar_senha, criar_token, verificar_token

class Tarefa(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    titulo: str
    concluida: bool = False

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5174"],
    allow_methods=["*"],
    allow_headers=["*"],
)

usuarios_db = {}
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

@app.on_event("startup")
def on_startup():
    criar_tabelas()
    usuarios_db["lana"] = hash_senha("senha123")

@app.get("/tarefas")
def listar(session: Session = Depends(get_session)):
    return session.exec(select(Tarefa)).all()

@app.get("/tarefas/{tarefa_id}")
def buscar(tarefa_id: int, session: Session = Depends(get_session)):
    tarefa = session.get(Tarefa, tarefa_id)
    if not tarefa:
        raise HTTPException(status_code=404, detail="não encontrada")
    return tarefa

@app.post("/tarefas")
def criar(tarefa: Tarefa, session: Session = Depends(get_session)):
    session.add(tarefa)
    session.commit()
    session.refresh(tarefa)
    return tarefa

@app.delete("/tarefas/{tarefa_id}")
def deletar(tarefa_id: int, session: Session = Depends(get_session)):
    tarefa = session.get(Tarefa, tarefa_id)
    if not tarefa:
        raise HTTPException(status_code=404, detail="não encontrada")
    session.delete(tarefa)
    session.commit()
    return {"mensagem": "deletada"}

@app.post("/login")
def login(form: OAuth2PasswordRequestForm = Depends()):
    senha_hash = usuarios_db.get(form.username)
    if not senha_hash or not verificar_senha(form.password, senha_hash):
        raise HTTPException(status_code=401, detail="credenciais inválidas")
    token = criar_token({"sub": form.username})
    return {"access_token": token, "token_type": "bearer"}

@app.get("/me")
def me(token: str = Depends(oauth2_scheme)):
    usuario = verificar_token(token)
    if not usuario:
        raise HTTPException(status_code=401, detail="token inválido")
    return {"usuario": usuario}