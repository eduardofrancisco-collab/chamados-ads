# API de Chamados de Suporte (chamados-ads)

**Instituição:** Universidade Federal do Cariri - UFCA  
**Curso:** Análise e Desenvolvimento de Sistemas - ADS  
**Disciplina:** Desenvolvimento WEB  
**Aluno:** Francisco Eduardo da Silva  
**Matrícula:** 2023009600  

## Objetivo
API REST de chamados de suporte desenvolvida com Python e Flask, utilizando `uv` para gerenciamento de ambiente e dependências. Nesta etapa, a aplicação permite cadastrar, listar e consultar chamados por identificador armazenados em memória.

## Pré-requisitos
- Python 3.14+
- [uv](https://docs.astral.sh/uv/) instalado

## Instalação das Dependências
Com o `uv` instalado, execute na raiz do projeto:

```bash
uv sync --locked
```

## Execução da Aplicação
Para executar localmente:

```bash
uv run flask --app app run
```

Para executar no GitHub Codespaces:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Endpoints Disponíveis

| Método | Rota | Descrição | Status de Retorno |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Verifica se a API está em funcionamento | `200 OK` |
| `POST` | `/chamados` | Cadastra um novo chamado em memória | `201 Created` |
| `GET` | `/chamados` | Lista todos os chamados cadastrados | `200 OK` |
| `GET` | `/chamados/{id}` | Consulta um chamado específico pelo ID | `200 OK` ou `404 Not Found` |


## Exemplo de Cadastro (`POST /chamados`)

Envie uma requisição **POST** (via Postman ou ferramenta similar) para `http://localhost:5000/chamados` com o corpo (**Body > raw > JSON**):

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}

Resposta esperada (`201 Created` com `Content-Type: application/json`):

```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}
```