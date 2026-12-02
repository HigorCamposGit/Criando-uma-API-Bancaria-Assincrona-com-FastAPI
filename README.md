# 🏦 Desafio DIO Criar uma API Bancária Assíncrona, FastAPI, JWT, PostgreSQL, Docker.


API RESTful assíncrona desenvolvida em Python com **FastAPI**, **SQLAlchemy (Async)**, **PostgreSQL** e **Docker** para gerenciamento de autenticação JWT, contas, depósitos, saques e consulta de extrato. Projeto feito com base nas aulas da **Formação Python Backend Developer**

---
## Visão Geral e Arquitetura

O projeto estrutura a aplicação em camadas para separar rotas HTTP, regras de negócio, acesso a dados assíncrono e validações de entrada:

- **`app/main.py`**: inicialização da aplicação FastAPI, metadados da documentação (`/docs`, `/redoc`, `/openapi.json`), inclusão do roteador `/api/v1` e rota raiz de verificação de status (`GET /`).
- **`app/core/`**: configurações da aplicação e segurança/autenticação via JWT.
- **`app/api/v1/`**: endpoints da versão 1 da API (autenticação, contas e transações).
- **`app/schemas/`**: contratos de entrada e saída com validação de dados (incluindo restrições de valores positivos e tipos de operação).
- **`app/crud/`**: operações assíncronas no banco de dados, processamento de transações (`DEPOSIT` e `WITHDRAW`), controle de saldo e geração de extrato.
- **`docker-compose.yml` e `Dockerfile`**: orquestração dos serviços da API e do banco PostgreSQL em containers.

---

## O que Foi Implementado e Validado

Para colocar a API em funcionamento de ponta a ponta e garantir consistência nas operações financeiras, foram realizados os seguintes pontos:

1. **Persistência e processamento de transações (`CRUDTransaction`)**: implementação de `process_transaction` e `get_statement` com SQLAlchemy assíncrono, garantindo atualização correta do saldo da conta e registro cronológico das movimentações.
2. **Regras de negócio e integridade de saldo**: validação de depósitos e saques, bloqueio de saques acima do saldo disponível com retorno HTTP `400` (`Saldo insuficiente para realizar o saque.`) sem alterar o saldo da conta.
3. **Validação de entradas e autenticação**: bloqueio de valores zerados ou negativos e de tipos de operação inválidos com retorno `422`, além de proteção de rotas autenticadas via JWT retornando `401` quando o cabeçalho `Authorization` está ausente ou inválido.
4. **Execução conteinerizada**: subida e validação dos serviços com Docker Compose, verificação de saúde nos logs do Uvicorn e testes de ponta a ponta via endpoints e Swagger UI (`/docs`).

---

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-Framework-brightgreen)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-Async-orange)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-14-blue)
![JWT](https://img.shields.io/badge/Auth-JWT-informational)
![Docker](https://img.shields.io/badge/Docker-Compose-important)
![License](https://img.shields.io/badge/License-MIT-lightgrey)


---

## Pré-requisitos

- **Docker** e **Docker Compose** instalados e em execução.
- **Git** (para clonar ou versionar o repositório).

---

##  Conecte-se Comigo

<p align="center">
  <img src="https://github.com/HigorCamposGit.png" width="100px" style="border-radius: 50%;" alt="Foto de Higor de Campos" /><br />
  <b>Projeto atualizado por:</b> <a href="https://github.com/HigorCamposGit">Higor de Campos</a>
</p>

---

