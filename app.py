from pathlib import Path
from flask import Flask, request
from flasgger import Swagger

from db import init_app, get_db

# Criando a aplicação flask, ou seja, nossa API
app = Flask(__name__)

# Criar uma pasta para salvar o banco de dados
Path(app.instance_path).mkdir(parents=True, exist_ok=True)
# Colocar nome dessa pasta + arquivo de bd no config["DATABASE"]
app.config["DATABASE"] = str(Path(app.instance_path) / "chamados.sqlite")
# Iniciar a nossa aplicação registrando o banco de dados
init_app(app)

# Criar a interface da documentação da nossa API
swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de chamados",
        "version": "0.1",
        "description": "Projeto da disciplina ADS0021"
    }
})


def validar_dados(dados, campos):
    if not isinstance(dados, dict):
        return "Envie um objeto JSON"
    for campo in campos:
        valor = dados.get(campo, None)
        if not isinstance(valor, str) or not valor.strip():
            return f"O campo {campo} está vazio. Por favor preencha"
    return None


"""
Rotas da Aplicação
"""


@app.get("/")
def inicio():
    """Rota Inicial da Aplicação
    Verifica se a API de chamados está em funcionamento.
    ---
    tags:
      - Geral
    responses:
      200:
        description: API em funcionamento
    """
    return {
        "mensagem": "API de chamados em funcionamento"
    }, 200


@app.post("/chamados")
def create_chamado():
    """Cadastrar Chamado
    Esta rota cadastra um novo chamado no banco de dados SQLite.
    ---
    tags:
      - Chamados
    parameters:
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, prioridade]
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado criado com sucesso
      400:
        description: Dados inválidos ou campos obrigatórios vazios
    """
    dados = request.get_json(silent=True)

    erro = validar_dados(dados, ["titulo", "descricao", "solicitante", "prioridade"])
    if erro:
        return {"mensagem": erro}, 400

    db = get_db()
    with db:
        cursor = db.execute(
            "INSERT INTO chamados (titulo, descricao, solicitante, prioridade) "
            "VALUES (?, ?, ?, ?)",
            (
                dados["titulo"].strip(),
                dados["descricao"].strip(),
                dados["solicitante"].strip(),
                dados["prioridade"].strip(),
            )
        )

    chamado = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (cursor.lastrowid,)
    ).fetchone()

    return dict(chamado), 201


@app.get("/chamados")
def read_chamados():
    """Listar Chamados
    Retorna todos os chamados cadastrados no banco de dados.
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados cadastrados (ou array vazio)
    """
    db = get_db()
    chamados = db.execute("SELECT * FROM chamados ORDER BY id").fetchall()
    return [dict(chamado) for chamado in chamados], 200


@app.get("/chamados/<int:chamado_id>")
def read_chamado(chamado_id):
    """Consultar Chamado por ID
    Retorna o chamado correspondente ao identificador informado.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
    responses:
      200:
        description: Chamado encontrado
      404:
        description: Chamado não encontrado
    """
    db = get_db()
    chamado = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (chamado_id,)
    ).fetchone()

    if chamado is None:
        return {"mensagem": "Chamado não encontrado"}, 404

    return dict(chamado), 200


@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    """Atualizar Chamado
    Atualiza os dados de um chamado existente no banco preservando o ID.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado a ser atualizado
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, prioridade, status]
          properties:
            titulo:
              type: string
              example: Impressora sem conexão (atualizado)
            descricao:
              type: string
              example: Cabo de rede trocado, aguardando teste.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: alta
            status:
              type: string
              example: em_andamento
    responses:
      200:
        description: Chamado atualizado com sucesso
      400:
        description: Dados inválidos ou campos obrigatórios vazios
      404:
        description: Chamado não encontrado
    """
    dados = request.get_json(silent=True)

    erro = validar_dados(
        dados, ["titulo", "descricao", "solicitante", "prioridade", "status"]
    )
    if erro:
        return {"mensagem": erro}, 400

    db = get_db()
    with db:
        cursor = db.execute(
            "UPDATE chamados "
            "SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ? "
            "WHERE id = ?",
            (
                dados["titulo"].strip(),
                dados["descricao"].strip(),
                dados["solicitante"].strip(),
                dados["prioridade"].strip(),
                dados["status"].strip(),
                chamado_id,
            )
        )

    if cursor.rowcount == 0:
        return {"mensagem": "Chamado não encontrado"}, 404

    chamado = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (chamado_id,)
    ).fetchone()

    return dict(chamado), 200


@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    """Excluir Chamado
    Remove um chamado existente do banco de dados pelo identificador.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado a ser excluído
    responses:
      204:
        description: Chamado removido com sucesso (sem corpo)
      404:
        description: Chamado não encontrado
    """
    db = get_db()
    with db:
        cursor = db.execute(
            "DELETE FROM chamados WHERE id = ?",
            (chamado_id,)
        )

    if cursor.rowcount == 0:
        return {"mensagem": "Chamado não encontrado"}, 404

    return "", 204