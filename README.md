# API de Chamados de Suporte (chamados-ads)

**Instituição:** Universidade Federal do Cariri - UFCA  
**Curso:** Análise e Desenvolvimento de Sistemas - ADS  
**Disciplina:** Desenvolvimento WEB  
**Aluno:** Francisco Eduardo da Silva  
**Matrícula:** 2023009600  

## Objetivo
API REST de chamados de suporte desenvolvida com Python, Flask e Flasgger (Swagger 2.0), utilizando `uv` para gerenciamento de ambiente e dependências. A aplicação implementa o CRUD completo de chamados em memória.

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

## Documentação da API (Swagger / Flasgger)
Com a aplicação em execução, acesse:
- **Swagger UI:** `[http://127.0.0.1:5000/apidocs/](http://127.0.0.1:5000/apidocs/)`
- **Especificação OpenAPI (Swagger 2.0 JSON):** `[http://127.0.0.1:5000/apispec_1.json](http://127.0.0.1:5000/apispec_1.json)`

## Endpoints Disponíveis

| Método | Rota | Descrição | Status de Retorno |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Verifica se a API está em funcionamento | `200 OK` |
| `POST` | `/chamados` | Cadastra um novo chamado em memória | `201 Created` |
| `GET` | `/chamados` | Lista todos os chamados cadastrados | `200 OK` |
| `GET` | `/chamados/{id}` | Consulta um chamado específico pelo ID | `200 OK` ou `404 Not Found` |
| `PUT` | `/chamados/{id}` | Atualiza os dados de um chamado existente | `200 OK` ou `404 Not Found` |
| `DELETE` | `/chamados/{id}` | Remove um chamado pelo ID | `204 No Content` ou `404 Not Found` |

## Testes Manuais
O roteiro e os resultados dos testes manuais realizados pela Swagger UI estão registrados no arquivo [`TESTES.md`](TESTES.md).