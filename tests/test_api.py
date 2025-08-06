import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_cadastro_usuario():
    response = client.post("/cadastro", json={"email": "teste@email.com", "password": "123456"})
    assert response.status_code == 200
    assert "Usuário cadastrado" in response.json()["mensagem"] == "Usuário cadastrado com sucesso!"

def test_login_sucesso():
    client.post("/cadastro", json={"email": "login@email.com", "password": "senha123"})
    response = client.post("/login", json={"email": "login@email.com", "password": "senha123"})
    assert response.status_code == 200
    assert "Login bem-sucedido" in response.json()["mensagem"]

def test_login_erro():
    response = client.post("/login", json={"email": "x@email.com", "password": "errada"})
    assert response.status_code == 401
    assert "inválidas" in response.json()["detail"]