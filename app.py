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
