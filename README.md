# API de Chamados (`chamados-ads`)

API REST desenvolvida em Python com **Flask** e **Flasgger** (Swagger UI) com persistência em **SQLite**, criada para a disciplina **ADS0021** (Atividade #4 – CRUD persistido em SQLite).

## 1. Requisitos e instalação das dependências

- **Python 3.12+** (ou a versão configurada no projeto)
- **`uv`** instalado no ambiente

Clone o repositório e instale as dependências com o `uv`:

```bash
git clone https://github.com/EySerenaFMota25/chamados-ads.git
cd chamados-ads
uv sync --locked
```
## 2. Inicialização do Banco de Dados
O banco de dados `SQLite` é armazenado em `instance/chamados.sqlite` (psta ignorada pelo Git via `.gitignore`) a partir do arquivo `schema.sql`. A inicialização cria as tabelas necessárias sem apagar registros de um banco já inicializado:
```bash 
uv run flask --app app init-db
``` 
Caso o comando de inicialização do banco de dados no seu `db.py` tenha outro nome registrado na CLI do Flask, ajuste o subcomando acima para o nome definido na sua função `@click.command`.

## 3. Execução
Inicie o servidor de desenvolvimento do Flask com `uv`: 
```bash
uv run flask --app app run
```
A aplicação ficará disponível em `http://127.0.0.1:5000`.

## 4. Documentação Swagger (Flasgger)
Com a API em execução, acesse a documentação interativa em: 
- `http://127.0.0.1:5000/apidocs/`

## 5. Endpoints disponíveis 
| Método |  Rota |  Descrição | 
| :--- | :--- | :--- | 
| GET | / | Verifica se a API está funcionando |
| POST | /chamados | Cadastra um novo chamado no SQLite com `ststus` inicial `"aberto"` (`201`)
| GET | /chamados | Lista todos os chamados cadastrados (`200` ou `[]` se vazio)
| GET | /chamados/<id> | Consulta um chamado pelo `id` (`200` ou `404`)
| PUT | /chamados/<id> | Atualiza um chamado existente preservando o `id` (`200` ou `404`)
| DELETE | /chamados/<id> | Remove um chamado pelo `id` (`204` sem corpo ou `404`)

## Exemplos de JSON
Cadastro (`POST /chamados`) 
```json 
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```
## Atualização (`PUT /chamados/<id>`)
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "Cabo de rede reconectado, aguardando teste.",
  "solicitante": "Ana",
  "status": "em atendimento",
  "prioridade": "alta"
}
```

## Estrutura do projeto 
- `app.py` - Rotas da API, validações e configuração do Flasgger
- `db.py` - Gerenciamento da conexão com o SQLite e inicialização do banco de dados 
- `schema.sql` - Definição da tabela `chamados`
- `TESTES.md` - Registro dos testes de CRUD e persistência
- `pyproject.toml` e `uv.lock` - Dependências e lockfile gerenciados pelo `uv`
- `instance/` - Diretório local onde fica `chamados.sqlite` (não versionado)