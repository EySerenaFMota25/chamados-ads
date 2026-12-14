# Registro de Testes – API de Chamados (Persistência em SQLite)

## Ambiente e Execução
- **Projeto:** API de Chamados (`chamados-ads`) em Flask com persistência em SQLite (`instance/chamados.sqlite`)
- **Comando de inicialização da API:** `uv run flask --app app run`
- **Cliente HTTP utilizado:** Swagger UI (`http://127.0.0.1:5000/apidocs/`)
- **Observação:** Todos os testes abaixo foram executados utilizando os identificadores reais gerados pelo SQLite (`id` `5`, `6` e `7`), sem pressupor numeração inicial em `1`.

---

## 1. Cadastro e Persistência após Reinicialização (`id:5`)

### 1.1. Cadastro de chamado (`POST /chamados`)
- **Requisição:** `POST http://127.0.0.1:5000/chamados`
- **Corpo enviado (JSON):**
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```
Resultado obtido: Status 201 Created com o objeto JSON do chamado criado, contendo id: 5 e status: "aberto". 

### 1.2. Reinicialização da API e consulta por ID (`GET /chamados/5`) 
- Procedimento: Servidor Flask encerrado (`Ctrl+C`) e iniciado novamente (`uv run flask --app app run`).
- Requisição: `GET http://127.0.0.1:5000/chamados/5`
- Resultado obtido: Status `200 OK` retornando o chamado `id:5` com todos os dados mantidos no SQLite após o reinício.

# 2. Atualização e Persistência após Reinicialização `id:5`
### 2.1. Atualização de chamado existente (`PUT /chamados/5`)
- Requisição: `PUT http://127.0.0.1:5000/chamados/5`
- Corpo enviado (JSON):
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "Cabo de rede reconectado, aguardando teste.",
  "solicitante": "Ana",
  "status": "em atendimento",
  "prioridade": "alta"
}
```
- Resultado obtido: Status `200 OK` retornando o registro atualizado, preservando o `id:5`.

### 2.2. Reinicialização da API e conferência (`GET /chamados/5`)
- Procedimento: Servidor Flask encerrado (`Ctrl+C`) e iniciado novamente.
- Requisiçãp: `GET http://127.0.0.1:5000/chamados/5`
- Resultado obtido: Status `200 OK` confirmando que os novos valores foram persistidos no banco.

# 3. Exclusão e Persistência após Reinicialização (`id:5`)
### 3.1. Exclusão de chamado (`DELETE /chamados/5`)
- Requisição: `DELETE http://127.0.0.1:5000/chamados/5`
- Resultado obtido: Status `204 No Content` sem corpo na resposta.

### 3.2. Reinicialização da API e consulta após exclusão (`GET /chamados/5`)
- Procedimento: Servidor Flask encerrado (`Ctrl+C`) e iniciado novamente. 
- Requisição obtido: Status `404 Not Found` com corpo JSON `{"message":"Chamado não encontrado"}`.

# 4. Isolamento entre Registros (`id:6` e `id:7`)
### 4.1. Cadastro de dois novos chamados (`POST /chamados`)
- Requisição 1: `POST http://127.0.0.1:5000/chamados` --> Resultado: Status `201 Created`, gerado `id:6` com `status: "aberto"`.
- Requisição 2: `POST http://127.0.0.1:5000/chamados` --> Resultado: Status `201 Created`, gerado `id:7` com `status: "aberto"`.

### 4.2. Exclusão seletiva e listagem geral (`DELETE /chamados/6` e `GET /chamados`)
- Exclusão: `DELETE http://127.0.0.1:5000/chamados/6` --> Resultado: Status `404 Not Found` com mensagem JSON.
- Listagem geral (`GET http://127.0.0.1:5000/chamados`): Status `200 OK` retornando o array com os chamados ativos (`id: 1, 2, 3, 4 e 7`), confirmando que a exclusão do `id:6` não afetou o `id:7` nem os registros anteriores. 

# 5. Operações com IDs Inexistentes
- Consulta (`GET /chamados/6` após exclusão): Status `404 Not Found` com mensagem JSON.
- Atualização (`PUT /chamados/999` com JSON válido): Status `404 Not Found` com mensagem JSON.

# Considerações Finais
Todas as operações CRUD (`Create: POST, Read: GET, Update: PUT e Delete: DELETE`) estão persistindo corretamente no banco SQLite, mantendo os dados entre reinicializações da API, isolando alterações/exclusões por identificador e retornador `404` adequado para registros inexistentes. 