# 🧠 Document Finder API

API REST desenvolvida em **Python (FastAPI)** para **armazenar e buscar documentos** a partir de uma palavra-chave.  
O projeto utiliza **MongoDB** como banco de dados e segue uma arquitetura simples, organizada e performática — ideal para um cenário de microserviço backend.

---

## 🚀 Funcionalidades

- Criar documentos via método **POST**
- Buscar documentos por palavra-chave via **GET**
- Armazenamento em **MongoDB**
- Busca textual eficiente com **índice de texto ($text)**
- Validação automática de dados com **Pydantic**
- Logs e tratamento de exceções padronizados
- Documentação automática via **Swagger UI**

---

## 🧱 Estrutura do Projeto

├── app/
│ ├── main.py # Inicialização da aplicação FastAPI
│ ├── routers.py # Rotas da API
│ ├── service.py # Lógica de negócio (criar e buscar documentos)
│ ├── database.py # Conexão com MongoDB e criação de índices
│ ├── models.py # Modelos Pydantic (entrada e saída)
│ └── init.py
├── .env # Variáveis de ambiente (ex: MONGO_URL)
├── requirements.txt # Dependências do projeto
└── README.md


---

## ⚙️ Tecnologias Utilizadas

| Tecnologia | Descrição |
|-------------|------------|
| **Python 3.11+** | Linguagem principal |
| **FastAPI** | Framework web moderno e performático |
| **MongoDB** | Banco de dados NoSQL para armazenar documentos |
| **Motor (async driver)** | Driver assíncrono para comunicação com MongoDB |
| **Uvicorn** | Servidor ASGI para rodar a aplicação |
| **Pydantic** | Validação e serialização dos modelos de dados |
| **Logging** | Registro de logs para depuração e auditoria |

---

## 🧩 Endpoints

### 📄 Criar Documento

**POST** `/documento`

#### Exemplo de corpo da requisição
```json
{
  "titulo": "Os impactos sociais na Era da informação",
  "autor": "João da Silva",
  "conteudo": "A informação mudou a forma como vivemos...",
  "data": "2025-01-01"
}
```


#### Resposta de sucesso
"Documento criado com sucesso!"

🔍 Buscar Documento

GET /documento?palavraChave=informação
```json
[
  {
    "titulo": "Os impactos sociais na Era da informação",
    "autor": "João da Silva",
    "conteudo": "A informação mudou a forma como vivemos...",
    "data": "2025-01-01"
  }
]
```

#### Resposta quando nenhum documento é encontrado
```json
{
  "detail": "Nenhum documento encontrado"
}
```

🧠 Lógica de Busca

A busca é realizada utilizando o operador $text do MongoDB, que permite pesquisar palavras específicas dentro de campos indexados como texto.

Um índice composto é criado automaticamente nos campos titulo, autor e conteudo:

collection.create_index([
    ("titulo", "text"),
    ("autor", "text"),
    ("conteudo", "text")
])

🧰 Instalação e Execução
# Criar ambiente virtual e instalar dependências

python -m venv venv
source venv/bin/activate  # (Linux/Mac)
venv\Scripts\activate     # (Windows)

pip install -r requirements.txt


# Configurar o MongoDB no bash
mongod

#  Executar a aplicação
uvicorn app.main:app --reload

🧱 Boas práticas adotadas

Estrutura modular (separação clara entre camadas)

Tipagem forte com Pydantic e Python typing

Tratamento consistente de erros e exceções

Log de operações relevantes

Uso de índices para melhorar performance de busca

Documentação automática e exemplos no Swagger



🧭 Possíveis melhorias futuras

Adicionar autenticação JWT

Paginação nos resultados de busca

Testes automatizados completos (unitários e integração)

Containerização com Docker Compose (API + MongoDB)

Deploy em ambiente cloud (Render, Railway, ou AWS)


👨‍💻 Autor

Gustavo Moreira Peleje
Desenvolvedor Backend Python
📧 gustavo.peleje8@gmail.com