from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.models import UserCreate, UserLogin
from app.database import add_user, authenticate_user

app = FastAPI()

# CORS para permitir requisições do front-end
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/cadastro")
def cadastrar_usuario(user: UserCreate):
    sucesso = add_user(user.email, user.password)
    if not sucesso:
        raise HTTPException(status_code=400, detail="Usuário já existe")
    return {"mensagem": "Usuário cadastrado com sucesso!"}

@app.post("/login")
def login(user: UserLogin):
    if authenticate_user(user.email, user.password):
        return {"mensagem": "Login bem-sucedido!"}
    raise HTTPException(status_code=401, detail="Credenciais inválidas")