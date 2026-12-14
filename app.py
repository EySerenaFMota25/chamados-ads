from flask import Flask

from pathlib import Path 
from db import init_app, get_db  
# Criando a aplicação flask, ou seja, a nossa API
app = Flask(__name__)


# Criar uma pasta para salvar o banco de dados 
Path(app.instance_path).mkdir(parents=True, exist_ok=True)

# "../instance"

# Colocar o nome dessa pasta + arquivo de bd no config["DATASET"]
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
            return f"O campo {campo} está vazio. Por favor, preencha"
    return None
        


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
    
# Obtem o conteúdo enviado via POST --> lembrar de importar o request
    dados = request.get_json()

    # Validar os dados
    erro = validar_dados(dados, ["titulo", "descricao", "solicitante", "prioridade"])

    if erro:
        return {"mensagem": erro}, 400

    # Salvar o banco de dados
    db = get_db()

    with db: 
       cursor = db.execute(
            "INSERT INTO chamados(titulo, descricao, solicitante, prioridade)"
            "VALUES (?, ?, ?, ?)", #preparados 
            (dados["titulo"].strip(), dados["descricao"].strip(), dados["solicitante"].strip(), dados["prioridade"].strip())
        )

    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (cursor.lastrowid,)).fetchone()
    print(dict(chamado))


    return {
        "message": "Chamado criado",
        "chamado": dict(chamado)
    }, 201
      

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
    db = get_db()
    rows = db.execute("SELECT * FROM chamados ORDER BY id DESC").fetchall()
    return [dict(row)for row in rows], 200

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
    db = get_db()
    chamado = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (chamado_id,),
    ).fetchone() 

    if chamado is None:
        return {"message": "Chamado não encontrado"},404
    return dict(chamado), 200
   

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
    dados = request.get_json()
    erro = validar_dados(dados, ["titulo", "descricao", "solicitante", "status", "prioridade"])
    if erro:
        return {"mensagem": erro}, 400
    db = get_db()
    with db:
        cursor = db.execute(
            "UPDATE chamados " 
            "SET titulo = ?, descricao = ?, solicitante = ?, status = ?, prioridade = ? "
            "WHERE  id = ?", 
            (
                dados["titulo"].strip(), dados["descricao"].strip(), dados["solicitante"].strip(), dados["status"].strip(), dados["prioridade"].strip(),
                chamado_id,)
        )
    if cursor.rowcount == 0:
        return {"message": "Chamado não encontrado"}, 404
    chamado = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (chamado_id,),
    ).fetchone()
    return dict(chamado), 200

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
    db = get_db()
    with db:
         cursor = db.execute(
              "DELETE FROM chamados WHERE id = ?",
              (chamado_id,),
        )

    if cursor.rowcount == 0:
        return {"message": "Chamado não encontrado"}, 404

    return "", 204

@app.get("/")
def inicio():
    return {
        "mensagem": "API funcionando"
    }