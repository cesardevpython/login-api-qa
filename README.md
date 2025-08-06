# Sistema de Cadastro e Login com Testes Automatizados

Este projeto simula um sistema de autenticação com cadastro e login de usuários, usando:
- FastAPI (Back-end / API REST)
- HTML + JS básico (Front-end)
- Pytest (testes automatizados)

## Executar o sistema:

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Acesse: http://localhost:8000/docs para testar via Swagger ou via HTML/JS.

## Rodar os testes:
```bash
pytest tests/ > relatorios/relatorio_testes.txt
