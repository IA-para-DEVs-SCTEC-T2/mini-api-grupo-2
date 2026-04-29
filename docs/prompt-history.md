# Prompt History

Record of all prompts used during the development of this project.

---

## 1. Project Setup & API Creation

**Prompt:**
> Crie uma API REST com python 3.11 utilizando FastAPI. Utilize clean code, o principio SOLID. Utilize nomes e termos em inglês.
> Crie GET /items. Retorne uma lista em JSON. Use IA para gerar a rota, o modelo e os dados mockados.
> Crie POST /items. Receba JSON no body e adicione à lista. Peça à IA para incluir validação de campos.
> Crie DELETE /items/{id}. Remova o item. Peça tratamento de erro para IDs inexistentes (404).

**Result:**
- Created layered architecture: models, repositories, services, routers
- Implemented `GET /items`, `POST /items`, `DELETE /items/{id}`
- Added Pydantic validation and 404 error handling
- Added 5 mock items as seed data

---

## 2. Dependency Installation Error — uvicorn not recognized

**Prompt:**
> Ao instalar as dependencias obtive os seguinte erro: O termo 'uvicorn' não é reconhecido como nome de cmdlet, função, arquivo de script ou programa operável.

**Result:**
- Identified that uvicorn was installed but not on PATH
- Solution: use `python -m uvicorn app.main:app --reload`

---

## 3. Build Error — pydantic-core wheel

**Prompt:**
> ERROR: Failed building wheel for pydantic-core

**Result:**
- Identified that pydantic v2 requires Rust to compile pydantic-core
- Downgraded to `pydantic==1.10.13` (pure Python, no Rust required)
- Updated `requirements.txt` with compatible versions
- Updated code: replaced `model_dump()` with `dict()` and `from_attributes` with `orm_mode`

---

## 4. Build Error persists — pydantic-core still failing

**Prompt:**
> o erro continua: Failed building wheel for pydantic-core

**Result:**
- Confirmed pydantic v1 as the fix
- Updated `requirements.txt`:
  - `fastapi==0.100.1`
  - `uvicorn[standard]==0.23.2`
  - `pydantic==1.10.13`

---

## 5. Runtime Error — Python 3.14 incompatibility

**Prompt:**
> Process SpawnProcess-1: [...] pydantic.errors.ConfigError: unable to infer type for attribute "name"

**Result:**
- Identified that the user was running Python 3.14, which is not yet supported by FastAPI 0.100.1 + pydantic 1.x
- Recommended installing Python 3.11 alongside 3.14
- Instructed to use `py -3.11` to target the correct interpreter

---

## 6. Install Python 3.11 via terminal

**Prompt:**
> instale o python 3.11 direto pelo terminal

**Result:**
- Installed Python 3.11.9 via `winget install Python.Python.3.11`
- Installed all dependencies with `py -3.11 -m pip install -r requirements.txt`
- All packages installed successfully

---

## 7. Add .gitignore

**Prompt:**
> adicione um gitignore no repositorio

**Result:**
- Created `.gitignore` covering Python cache, virtual environments, `.env` files, IDEs, OS files, logs, and test artifacts

---

## 8. Update README.md

**Prompt:**
> atualize o readme.md com o necessário para rodar, uma visão geral sobre a aplicação e as rotas

**Result:**
- Updated `README.md` with project overview, folder structure, setup instructions, and full API route documentation with request/response examples

---

## 9. Create prompt history

**Prompt:**
> crie um diretorio chamado docs e adicione um arquivo com o historico de prompts

**Result:**
- Created `docs/prompt-history.md` with the full prompt history of the project
