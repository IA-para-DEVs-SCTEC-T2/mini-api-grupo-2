# FastAPI Items REST API

Uma API REST moderna e eficiente para gerenciamento de itens, construída com Python 3.11 e FastAPI, seguindo princípios SOLID e clean code.

## 📋 Sobre o Projeto

Esta API fornece operações CRUD (Create, Read, Delete) para gerenciar uma coleção de itens. O projeto foi desenvolvido com foco em:

- **Simplicidade**: API REST com semântica HTTP padrão
- **Validação**: Validação abrangente de entrada com mensagens de erro claras
- **Manutenibilidade**: Separação clara de responsabilidades seguindo princípios SOLID
- **Testabilidade**: Injeção de dependências e interfaces claras para testes fáceis
- **Type Safety**: Type hints completos em todo o código

## 🚀 Tecnologias

- **Python 3.11** - Python moderno com type hints aprimorados
- **FastAPI** - Framework web de alta performance com documentação OpenAPI automática
- **Pydantic** - Validação de dados usando anotações de tipo Python
- **Uvicorn** - Servidor ASGI para executar a aplicação
- **Pytest** - Framework de testes
- **Hypothesis** - Testes baseados em propriedades

## 📁 Estrutura do Projeto

```
mini-api-grupo-2/
├── app/
│   ├── models/          # Modelos Pydantic para validação de dados
│   │   └── item.py
│   ├── repositories/    # Camada de acesso a dados
│   │   ├── base.py
│   │   └── item_repository.py
│   ├── services/        # Lógica de negócio
│   │   └── item_service.py
│   ├── routers/         # Definições de rotas da API
│   │   └── items.py
│   └── main.py          # Ponto de entrada da aplicação
├── tests/               # Testes unitários e de integração
│   ├── conftest.py
│   ├── test_models.py
│   ├── test_service.py
│   ├── test_main.py
│   └── test_error_handling.py
├── requirements.txt     # Dependências do projeto
├── run_server.py        # Script para iniciar o servidor
└── README.md
```

## 🏗️ Arquitetura

O projeto segue uma arquitetura em camadas:

```
┌─────────────────────────────────────┐
│    API Layer (Routes)               │  ← Endpoints HTTP
│    - Definições de endpoints        │
│    - Request/Response handling      │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│    Service Layer (Business)         │  ← Lógica de negócio
│    - Regras de negócio              │
│    - Orquestração de validação      │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│    Repository Layer (Data)          │  ← Acesso a dados
│    - Abstração de acesso a dados    │
│    - Gerenciamento de armazenamento │
└─────────────────────────────────────┘
```

## 🔧 Instalação

### Pré-requisitos

- Python 3.11 ou superior
- pip (gerenciador de pacotes Python)

### Passos

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd mini-api-grupo-2
```

2. Crie um ambiente virtual (recomendado):
```bash
python -m venv venv
```

3. Ative o ambiente virtual:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

4. Instale as dependências:
```bash
pip install -r requirements.txt
```

## ▶️ Como Executar

### Iniciar o servidor

```bash
python run_server.py
```

Ou usando uvicorn diretamente:
```bash
uvicorn app.main:app --reload
```

O servidor estará disponível em: **http://localhost:8000**

### Acessar a documentação

- **Swagger UI (Interativo)**: http://localhost:8000/docs
- **ReDoc (Alternativo)**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## 📡 Endpoints da API

### GET /items
Retorna todos os itens da coleção.

**Resposta de sucesso (200):**
```json
[
  {
    "id": 1,
    "name": "Laptop",
    "description": "High-performance laptop",
    "price": 999.99,
    "tax": 80.00
  }
]
```

### POST /items
Cria um novo item na coleção.

**Corpo da requisição:**
```json
{
  "name": "Keyboard",
  "description": "Mechanical keyboard",
  "price": 75.00,
  "tax": 6.00
}
```

**Resposta de sucesso (201):**
```json
{
  "id": 4,
  "name": "Keyboard",
  "description": "Mechanical keyboard",
  "price": 75.00,
  "tax": 6.00
}
```

**Erros possíveis:**
- `422 Unprocessable Entity` - Dados inválidos (campo obrigatório ausente, tipo inválido, etc.)

### DELETE /items/{item_id}
Remove um item da coleção pelo ID.

**Resposta de sucesso (204):**
- Sem conteúdo

**Erros possíveis:**
- `404 Not Found` - Item não encontrado
- `422 Unprocessable Entity` - ID inválido (não é um inteiro)

## 📊 Schema de Dados

### Item
```json
{
  "id": "integer (auto-gerado, único)",
  "name": "string (obrigatório, min 1 caractere)",
  "description": "string | null (opcional)",
  "price": "float (obrigatório, > 0)",
  "tax": "float | null (opcional, >= 0)"
}
```

### Regras de Validação

- **name**: Obrigatório, string não vazia
- **price**: Obrigatório, número positivo (> 0)
- **description**: Opcional, string
- **tax**: Opcional, número não negativo (>= 0)
- **id**: Auto-gerado, inteiros sequenciais começando em 1

## 🧪 Testes

O projeto possui uma suíte completa de testes com 44 casos de teste.

### Executar todos os testes

```bash
pytest
```

### Executar com cobertura

```bash
pytest --cov=app --cov-report=html
```

### Executar testes específicos

```bash
# Testes de modelos
pytest tests/test_models.py

# Testes de serviço
pytest tests/test_service.py

# Testes de erro
pytest tests/test_error_handling.py
```

### Categorias de Testes

- **Testes de Modelos**: Validação de dados Pydantic
- **Testes de Repositório**: Operações de armazenamento em memória
- **Testes de Serviço**: Lógica de negócio e tratamento de erros
- **Testes de API**: Endpoints HTTP end-to-end
- **Testes de Erro**: Validação, JSON malformado, IDs inválidos
- **Testes de Inicialização**: Verificação de dados mock

## 📝 Dados Mock

A aplicação inicia com 3 itens de exemplo:

```json
[
  {
    "id": 1,
    "name": "Laptop",
    "description": "High-performance laptop",
    "price": 999.99,
    "tax": 80.00
  },
  {
    "id": 2,
    "name": "Mouse",
    "description": "Wireless mouse",
    "price": 25.50,
    "tax": 2.00
  },
  {
    "id": 3,
    "name": "Keyboard",
    "description": null,
    "price": 75.00,
    "tax": null
  }
]
```

## 🔍 Tratamento de Erros

A API fornece mensagens de erro claras e descritivas:

| Cenário | Status Code | Exemplo de Resposta |
|---------|-------------|---------------------|
| Campo obrigatório ausente | 422 | `{"detail": [{"loc": ["body", "name"], "msg": "field required"}]}` |
| Tipo de campo inválido | 422 | `{"detail": [{"loc": ["body", "price"], "msg": "value is not a valid float"}]}` |
| JSON malformado | 422 | `{"detail": "Expecting property name enclosed in double quotes"}` |
| Item não encontrado | 404 | `{"detail": "Item with id 999 not found"}` |
| Preço negativo | 422 | `{"detail": [{"loc": ["body", "price"], "msg": "ensure this value is greater than 0"}]}` |

## 🎯 Princípios de Design

### SOLID

- **Single Responsibility**: Cada módulo tem uma responsabilidade clara
- **Open/Closed**: Extensível através de interfaces abstratas
- **Liskov Substitution**: Implementações de repositório são intercambiáveis
- **Interface Segregation**: Interfaces focadas e específicas
- **Dependency Inversion**: Dependências injetadas, não instanciadas

### Clean Code

- Type hints completos em todo o código
- Docstrings abrangentes
- Nomes significativos em inglês
- Funções focadas em uma única responsabilidade
- Separação clara de responsabilidades

## 🛠️ Desenvolvimento

### Adicionar novos endpoints

1. Defina o modelo em `app/models/`
2. Implemente a lógica de repositório em `app/repositories/`
3. Adicione a lógica de negócio em `app/services/`
4. Crie as rotas em `app/routers/`
5. Escreva testes em `tests/`

### Executar em modo de desenvolvimento

O servidor usa hot reload por padrão, então alterações no código são automaticamente recarregadas:

```bash
python run_server.py
```

## 📄 Licença

Este projeto foi desenvolvido para fins educacionais.

## 👥 Autores

Grupo 2 - Projeto FastAPI Items REST API

---

**Documentação gerada automaticamente** | Última atualização: 2026
