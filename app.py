from flask import Flask, request
from flasgger import Swagger

# Criando a aplicação flask, ou seja, nossa API
app = Flask(__name__)

# Criar a interface da documentação da nossa API
swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de chamados",
        "version": "0.1",
        "description": "Projeto da disciplina ADS0021"
    }
})

"""
Variáveis para salvar os dados do chamado -- TEMPORÁRIO
"""
chamados = []
proximo_id = 1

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
    Esta rota cadastra um novo chamado na API.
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
    """
    # declara as variáveis globais
    global chamados
    global proximo_id

    # obtem o conteúdo enviado via POST --> lembrar de importar o request
    chamado = request.get_json()

    # adiciona um id e o status inicial ao chamado
    chamado["id"] = proximo_id
    chamado["status"] = "aberto"

    # adiciona o novo chamado à nossa lista de chamados
    chamados.append(chamado)

    # incrementa o próximo ID
    proximo_id += 1

    return chamado, 201


@app.get("/chamados")
def read_chamados():
    """Listar Chamados
    Retorna todos os chamados cadastrados em memória.
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados cadastrados (ou array vazio)
    """
    global chamados
    return chamados, 200


@app.get("/chamados/<int:chamado_id>")
def read_chamado(chamado_id):
    """Consultar Chamado por ID
    Retorna o chamado que tem id == chamado_id.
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
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {"mensagem": "Chamado não encontrado"}, 404


@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    """Atualizar Chamado
    Atualiza os dados de um chamado existente preservando o ID.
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
          required: [titulo, descricao, solicitante, status, prioridade]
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
            status:
              type: string
              example: em_andamento
            prioridade:
              type: string
              example: alta
    responses:
      200:
        description: Chamado atualizado com sucesso
      404:
        description: Chamado não encontrado
    """
    # 1 - Localizar o chamado que o usuário/cliente quer editar
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - obter os dados do cliente
            dados = request.get_json()

            # 3 - Atualizar informações preservando o ID
            dados["id"] = chamado_id
            chamados[indice] = dados

            # 4 - retornar o resultado para o cliente
            return dados, 200

    return {"mensagem": "Chamado não encontrado"}, 404


@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    """Excluir Chamado
    Remove um chamado existente da memória pelo identificador.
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
    # 1 - Localizar o chamado que o usuário/cliente quer excluir
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - Excluir o chamado da lista
            chamados.pop(indice)
            return "", 204

    return {"mensagem": "Chamado não encontrado"}, 404
