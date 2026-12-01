from flask import Flask, request

app = Flask(__name__)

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
    """Rota Inicial da Aplicação"""
    return {
        "mensagem": "API de chamados em funcionamento"
    }

@app.post("/chamados")
def create_chamado():
    """Salva um chamado"""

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
def get_chamados():
    global chamados
    return chamados

@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    """Retorna o chamado que tem id == chamado_id"""
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {"mensagem": "Chamado não encontrado"}, 404