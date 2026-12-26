# Colheita — sistema de pedidos da Cooperativa Colheita Viva

Aplicação web em Python/Flask usada como carga de trabalho em todas as aulas. Ela é propositalmente simples: o foco da disciplina é **onde e como** ela roda.

## Rotas

| Método | Rota | Descrição |
|---|---|---|
| GET | `/` | Vitrine HTML com os produtos (mostra versão, host e banco) |
| GET | `/health` | Saúde da aplicação e do banco (200 ou 503) |
| GET/POST | `/api/produtos` | Lista / cria produtos |
| POST | `/api/produtos/<id>/foto` | Envia foto (campo `foto`); vai para S3 se `FOTOS_BUCKET` estiver definido |
| GET/POST | `/api/pedidos` | Lista / cria pedidos (`{"cliente":"Ana","produto_id":1,"quantidade":2}`) |
| DELETE | `/api/pedidos/<id>` | Apaga um pedido |
| POST | `/api/exportar` | Exporta pedidos em JSON Lines para `s3://DADOS_BUCKET/pedidos/dt=AAAA-MM-DD/` (Athena) |

## Configuração (variáveis de ambiente)

| Variável | Padrão | Uso |
|---|---|---|
| `DATABASE_URL` | `sqlite:///colheita.db` | Ex.: `postgresql+psycopg2://user:senha@host:5432/colheita` |
| `FOTOS_BUCKET` | vazio (disco local) | Bucket S3 das fotos (Aula 03) |
| `DADOS_BUCKET` | vazio | Bucket do data lake (Aula 13) |
| `AWS_REGION` | `us-east-1` | Região AWS |
| `APP_VERSAO` | `1.0.0` | Aparece em `/` e `/health` (útil para ver deploys) |
| `PORT` | `8000` | Porta quando executado com `python app.py` |

Os logs saem em **JSON no stdout**, prontos para o CloudWatch Logs (Aula 14).

## Executar

```bash
# Local, com SQLite (Aula 01)
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py                       # http://localhost:8000

# Contêiner (Aula 08)
docker build -t colheita .
docker run -p 8000:8000 colheita

# Com PostgreSQL via Compose (Aula 08)
docker compose up --build
```

## Simular a Festa do Morango

```bash
./festa-do-morango.sh http://localhost:8000 2000 50   # 2000 pedidos, 50 simultâneos
```

## Arquivos

| Arquivo | Para quê |
|---|---|
| `app.py` | A aplicação inteira (expõe `app` e `application`, nome esperado pelo Elastic Beanstalk) |
| `requirements.txt` | Dependências fixadas |
| `Dockerfile` | Build multi-stage, usuário não-root, healthcheck |
| `compose.yaml` | App + PostgreSQL |
| `Procfile` | Comando de inicialização no Elastic Beanstalk |
| `festa-do-morango.sh` | Gerador de carga simples (curl + xargs) |
