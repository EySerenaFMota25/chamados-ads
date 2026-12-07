from flask import Flask, request

app = Flask(__name__)

"""
Variáveis para salvar os dados do chamado -- TEMPORÁIO
"""
chamados = []
proximo_id = 1

"""
ROTAS da aplicação:
"""

@app.get("/")
def inicio():
    """Rota inicial da aplicação"""
    return {
        "mensagem": "API funcionando"
    }

@app.post("/chamados")
def create_chamado():
    """Salva o chamado"""
    
    #declara as variáveis globais
    global chamados 
    global proximo_id

    #obtem o conteúdo enviado via POST --> lembrar de importar o request
    #chamado = request.get_json()

    #adiciona um id ao chamado
    #chamado ["id"] = proximo_id

   #adiciona o novo chamado a nossa lista de chamados
    #chamados.append(chamado)

    #incremeta o proximo_id
    #proximo_id += 1

    chamado = request.get_json()
    chamado["id"] = proximo_id
    chamado["status"] = "aberto"

    chamados.append(chamado)
    proximo_id += 1

    return chamado, 201

@app.get("/chamados")
def read_chamados():
    global chamados
    return chamados

@app.get("/chamados/<int:chamado_id>") 
def read_chamado_by_id(chamado_id):
    """Retorna o chamado que tem id == chamado_id"""
    for chamado in chamados:
        if chamado ["id"] == chamado_id:
            return chamado, 200


    return {"message": "Chamado não encontrado"}, 404

@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    # 1 - Localizar o chamado que o usuário/cliente quer editar:
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - Obeter os dados do cliente:
            dados = request.get_json()

            # 3 - Atualizar as informações:
            dados["id"] = chamado_id
            chamados[indice] = dados

            # 4 - Retornar o resultado para o cliente:
            return {
                "message": "Chamado editado",
                "chamado": dados
            }, 200 
    return {"message": "Chamado não encontrado"}, 404 

@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    # 1 - Localizar o chamado que o usuário/cliente quer excluir
    for indice, chamado in enumerate(chamados):
        if chamado ["id"] == chamado_id:
            # 2 - Excluir o chamado da lista 
            chamados.pop(indice)
            return{
                "message": "Chamado removido com sucesso!"
            }, 200
        return {"message": "Chamado não encontrado"}, 404

# CRUD (Create, Read, Update, Delete)