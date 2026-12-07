# Registro de Testes Manuais do CRUD (Swagger UI)

Os testes abaixo foram executados sequencialmente através da interface do Swagger UI (`/apidocs/`), com o servidor Flask recém-iniciado e armazenamento em memória.

---

### Passo 1: Listar chamados sem registros
* **Operação executada:** `GET /chamados`
* **Resultado esperado:** Status HTTP `200` e array vazio `[]`.
* **Status e resultado observados:** Status HTTP `200` com retorno `[]`.
* **Indicação:** Sucesso

---

### Passo 2: Cadastrar dois chamados diferentes
* **Operação executada:** `POST /chamados` (2 execuções)
* **JSON enviado (Chamado 1):**
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```
* **JSON enviado (Chamado 2):**
```json
{
  "titulo": "Monitor não liga",
  "descricao": "Tela preta ao pressionar o botão de energia.",
  "solicitante": "Carlos",
  "prioridade": "alta"
}
```
* **Resultado esperado:** Status HTTP `201` em ambos, com IDs distintos (`1` e `2`) e status inicial `"aberto"`.
* **Status e resultado observados:** Status HTTP `201` para ambos. O primeiro retornou `id: 1` e `status: "aberto"`. O segundo retornou `id: 2` e `status: "aberto"`.
* **Indicação:** Sucesso

---

### Passo 3: Listar os chamados cadastrados
* **Operação executada:** `GET /chamados`
* **Resultado esperado:** Status HTTP `200` contendo os dois registros cadastrados.
* **Status e resultado observados:** Status HTTP `200` retornando o array com os chamados de ID `1` e ID `2`.
* **Indicação:** Sucesso

---

### Passo 4: Consultar cada chamado pelo ID
* **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
* **Resultado esperado:** Status HTTP `200` e os dados correspondentes a cada ID.
* **Status e resultado observados:** Status HTTP `200` em ambas as consultas, exibindo exatamente os dados respectivos de cada chamado.
* **Indicação:** Sucesso

---

### Passo 5: Atualizar o primeiro chamado
* **Operação executada:** `PUT /chamados/1`
* **JSON enviado:**
```json
{
  "titulo": "Impressora configurada",
  "descricao": "Driver reinstalado e impressora funcionando na rede.",
  "solicitante": "Ana",
  "status": "resolvido",
  "prioridade": "baixa"
}
```
* **Resultado esperado:** Status HTTP `200`, mesmo ID (`1`) e campos atualizados.
* **Status e resultado observados:** Status HTTP `200`, mantendo `id: 1` e retornando todos os campos atualizados conforme enviado.
* **Indicação:** Sucesso

---

### Passo 6: Consultar os dois chamados novamente
* **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
* **Resultado esperado:** Status HTTP `200`, com o primeiro chamado atualizado e o segundo preservado.
* **Status e resultado observados:** Status HTTP `200`. O chamado `1` exibiu os dados atualizados (`status: "resolvido"`) e o chamado `2` permaneceu inalterado.
* **Indicação:** Sucesso

---

### Passo 7: Excluir o primeiro chamado
* **Operação executada:** `DELETE /chamados/1`
* **Resultado esperado:** Status HTTP `204`, sem corpo na resposta.
* **Status e resultado observados:** Status HTTP `204` com corpo de resposta vazio.
* **Indicação:** Sucesso

---

### Passo 8: Consultar o chamado excluído
* **Operação executada:** `GET /chamados/1`
* **Resultado esperado:** Status HTTP `404` e mensagem JSON informando que não foi encontrado.
* **Status e resultado observados:** Status HTTP `404` com retorno `{"message": "Chamado não encontrado"}`.
* **Indicação:** Sucesso

---

### Passo 9: Listar novamente os chamados
* **Operação executada:** `GET /chamados`
* **Resultado esperado:** Status HTTP `200` contendo apenas o segundo chamado.
* **Status e resultado observados:** Status HTTP `200` retornando um array com apenas o chamado de `id: 2`.
* **Indicação:** Sucesso

---

### Passo 10: Atualizar e excluir um ID inexistente
* **Operação executada:** `PUT /chamados/99` e `DELETE /chamados/99`
* **JSON enviado no PUT:**
```json
{
  "titulo": "Teste inexistente",
  "descricao": "Tentativa de edição",
  "solicitante": "Teste",
  "status": "aberto",
  "prioridade": "baixa"
}
```
* **Resultado esperado:** Status HTTP `404` em ambas as operações, sem alterar os registros existentes.
* **Status e resultado observados:** Status HTTP `404` com retorno `{"message": "Chamado não encontrado"}` nas duas requisições, mantendo o chamado `2` intacto.
* **Indicação:** Sucesso
