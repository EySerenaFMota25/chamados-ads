# chamados-ads  
## API de Chamado 
Estudante: Eyshila Serena Ferreira Mota  
## Objetivo:  
API desenvolvida em Python com Flask para cadastro, listagem e consulta de chamados em memória.  
## Como executar?

1. Instale as dependências com `uv`:
```bash
uv synch --locked
```

2. Inicie o servidor Flask:
uv run flask run
A aplicação ficará disponível em http://127.0.0.1:5000 .

## Endpoints
Método GET   
Rota: /   
Descrição: verifica se a API está ativa   
Status HTTP: 200  

Método POST  
Rota: /chamados  
Descrição: cadastra um novo chamado em memória  
Status HTTP: 201  

Método GET  
Rota: /chamados  
Descrição: lista todos os chamados cadastrados  
Status HTTP: 200  

Método GET  
Rota: /chamados/:id  
Descrição: consulta um chamado pelo identificador  
Status HTTP: 200/404  

## Exemplo de cadastro (POST/chamados)
Requisição(JSON)  

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
} 
```
Resposta: `201 Created`   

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
