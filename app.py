from flask import Flask, request
from flasgger import Swagger

# Criando a aplicação flask, ou seja, a nossa API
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
ROTAS da aplicação:
"""

@app.get("/")
def inicio():
    """Rota inicial da aplicação
    Verifica se a API está funcionando
    ---
    tags: [Sistema]
    responses:
      200:
        description: API funcionando
    """
    return {
        "mensagem": "API funcionando"
    }

@app.post("/chamados")
def create_chamado():
    """Cadastrar chamado
    Esta rota cadastra os chamados na API
    ---
    tags: [Chamados]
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
              example: A impressora não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado criado
    """
    global chamados
    global proximo_id

    chamado = request.get_json()
    chamado["id"] = proximo_id
    chamado["status"] = "aberto"

    chamados.append(chamado)
    proximo_id += 1

    return chamado, 201

@app.get("/chamados")
def read_chamados():
    """Listar todos os chamados
    Retorna a lista completa de chamados cadastrados
    ---
    tags: [Chamados]
    responses:
      200:
        description: Lista de chamados retornada com sucesso
    """
    global chamados
    return chamados, 200

@app.get("/chamados/<int:chamado_id>")
def read_chamado_by_id(chamado_id):
    """Consultar chamado por ID
    Retorna o chamado correspondente ao ID informado
    ---
    tags: [Chamados]
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        example: 1
    responses:
      200:
        description: Chamado encontrado
      404:
        description: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {"message": "Chamado não encontrado"}, 404

@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    """Atualizar chamado
    Atualiza os dados de um chamado existente pelo ID
    ---
    tags: [Chamados]
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        example: 1
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, status, prioridade]
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: Cabo de rede reconectado, aguardando teste.
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: em atendimento
            prioridade:
              type: string
              example: alta
    responses:
      200:
        description: Chamado atualizado
      404:
        description: Chamado não encontrado
    """
    # 1 - Localizar o chamado que o usuário/cliente quer editar:
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - Obter os dados do cliente:
            dados = request.get_json()

            # 3 - Atualizar as informações:
            dados["id"] = chamado_id
            chamados[indice] = dados

            # 4 - Retornar o resultado para o cliente:
            return dados, 200

    return {"message": "Chamado não encontrado"}, 404

@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    """Excluir chamado
    Remove um chamado existente pelo ID
    ---
    tags: [Chamados]
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        example: 1
    responses:
      204:
        description: Chamado removido com sucesso
      404:
        description: Chamado não encontrado
    """
    # 1 - Localizar o chamado que o usuário/cliente quer excluir:
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - Excluir o chamado da lista:
            chamados.pop(indice)
            return "", 204

    return {"message": "Chamado não encontrado"}, 404
