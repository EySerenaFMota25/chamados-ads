# API de Chamados de Suporte (`chamados-ads`)

API RESTful desenvolvida em Python com Flask para o gerenciamento básico (CRUD em memória) de chamados de suporte técnico, documentada interativamente com Swagger/OpenAPI via Flasgger.

## Tecnologias Utilizadas

- Python 3.12+
- Flask
- Flasgger (Swagger UI / OpenAPI)
- uv

## Instalação e Execução

1. Clone o repositório e acesse a pasta do projeto:

```bash
git clone [https://github.com/EySerenaFMota25/chamados-ads.git](https://github.com/EySerenaFMota25/chamados-ads.git)
cd chamados-ads
```

2. Instale as dependências com o ```uv```:
```bash
uv sync --locked
```
3. Inicie o servidor Flask:
```bash
uv run flask --app app run
```
Aaplicação roda em ```http://127.0.0.1:5000```

## Documentação Interativa do Swagger/OpenAPI
- Swagger UI: ```http://127.0.0.1:5000/apidocs/```
- Especificação OpenAPI (JSON): ```http://127.0.0.1:5000/apidocs_1.json```

## Endopoints disponíveis
| Método | Rota | Descrição | Status de Retorno |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Verifica o status da API | `200 OK` |
| `GET` | `/chamados` | Lista todos os chamados cadastrados | `200 OK` |
| `POST` | `/chamados` | Cadastra um novo chamado | `201 Created`, `400 Bad Request` |
| `GET` | `/chamados/<chamado_id>` | Consulta um chamado pelo ID | `200 OK`, `404 Not Found` |
| `PUT` | `/chamados/<chamado_id>` | Atualiza um chamado existente pelo ID | `200 OK`, `400 Bad Request`, `404 Not Found` |
| `DELETE` | `/chamados/<chamado_id>` | Remove um chamado pelo ID | `204 No Content`, `404 Not Found` |

## Exemplos de requisição
Criar chamado (```POST /chamados```)
```JSON
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```
Atualizar chamado (`PUT /chamados/1`)
```JSON
{
  "titulo": "Impressora configurada",
  "descricao": "Driver reinstalado e impressora funcionando na rede.",
  "solicitante": "Ana",
  "status": "resolvido",
  "prioridade": "baixa"
}
```
## Registro de testes
O registro completo dos testes manuais executados na interface do Swagger UI está no arquivo TESTES.md