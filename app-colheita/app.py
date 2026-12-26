"""
Colheita — sistema de pedidos da Cooperativa Colheita Viva.

Aplicação propositalmente simples, usada como "carga de trabalho" ao longo
das 15 aulas da disciplina Implementação de Servidores em Nuvem.

Configuração por variáveis de ambiente (12-factor):
  DATABASE_URL   URL SQLAlchemy do banco. Padrão: sqlite:///colheita.db
                 Ex.: postgresql+psycopg2://user:senha@host:5432/colheita
  FOTOS_BUCKET   Nome do bucket S3 para fotos. Se vazio, salva em ./fotos
  DADOS_BUCKET   Bucket S3 para exportação de pedidos (Athena). Opcional.
  AWS_REGION     Região AWS. Padrão: us-east-1
  APP_VERSAO     Texto exibido no /health (útil em deploys). Padrão: 1.0.0
  PORT           Porta HTTP (quando executado com python app.py). Padrão: 8000
"""
import io
import json
import logging
import os
import socket
import sys
import time
from datetime import datetime, timezone

from flask import Flask, jsonify, request, render_template_string, g
from sqlalchemy import create_engine, text

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///colheita.db")
FOTOS_BUCKET = os.getenv("FOTOS_BUCKET", "")
DADOS_BUCKET = os.getenv("DADOS_BUCKET", "")
AWS_REGION = os.getenv("AWS_REGION", "us-east-1")
APP_VERSAO = os.getenv("APP_VERSAO", "1.0.0")
INICIO = time.time()

# ---------------------------------------------------------------- logging JSON
class JsonFormatter(logging.Formatter):
    def format(self, record):
        base = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "nivel": record.levelname,
            "msg": record.getMessage(),
            "host": socket.gethostname(),
        }
        if hasattr(record, "extra_campos"):
            base.update(record.extra_campos)
        return json.dumps(base, ensure_ascii=False)


handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(JsonFormatter())
log = logging.getLogger("colheita")
log.addHandler(handler)
log.setLevel(logging.INFO)

# ---------------------------------------------------------------- banco
engine = create_engine(DATABASE_URL, pool_pre_ping=True, future=True)

PK = "SERIAL PRIMARY KEY" if engine.dialect.name == "postgresql" else "INTEGER PRIMARY KEY AUTOINCREMENT"

SCHEMA = [
    f"""CREATE TABLE IF NOT EXISTS produtos (
        id {PK},
        nome VARCHAR(120) NOT NULL,
        produtor VARCHAR(120) NOT NULL,
        unidade VARCHAR(20) NOT NULL,
        preco NUMERIC(10,2) NOT NULL,
        estoque INTEGER NOT NULL,
        foto VARCHAR(300)
    )""",
    f"""CREATE TABLE IF NOT EXISTS pedidos (
        id {PK},
        cliente VARCHAR(120) NOT NULL,
        produto_id INTEGER NOT NULL,
        quantidade INTEGER NOT NULL,
        total NUMERIC(10,2) NOT NULL,
        criado_em VARCHAR(40) NOT NULL
    )""",
]

SEED = [
    ("Morango orgânico", "Sítio Boa Esperança", "bandeja 250g", 9.90, 400),
    ("Morango para geleia", "Sítio Boa Esperança", "kg", 18.00, 120),
    ("Geleia de morango", "Cozinha da Cooperativa", "pote 300g", 22.50, 80),
    ("Buquê de flores do campo", "Floricultura Vale Azul", "unidade", 35.00, 60),
    ("Alface hidropônica", "Horta Nova Atibaia", "pé", 4.50, 200),
    ("Mel silvestre", "Apiário Serra Verde", "pote 500g", 32.00, 50),
]


def init_db(tentativas=10):
    """Cria as tabelas e carrega dados iniciais. Tenta de novo se o banco
    ainda não estiver pronto (comum em Compose/Kubernetes/RDS)."""
    for n in range(1, tentativas + 1):
        try:
            with engine.begin() as conn:
                for ddl in SCHEMA:
                    conn.execute(text(ddl))
                if conn.execute(text("SELECT COUNT(*) FROM produtos")).scalar() == 0:
                    for p in SEED:
                        conn.execute(
                            text("INSERT INTO produtos (nome, produtor, unidade, preco, estoque) "
                                 "VALUES (:nome, :produtor, :unidade, :preco, :estoque)"),
                            dict(zip(["nome", "produtor", "unidade", "preco", "estoque"], p)),
                        )
            log.info("banco pronto", extra={"extra_campos": {"db": engine.dialect.name}})
            return
        except Exception as exc:  # noqa: BLE001
            log.warning(f"banco indisponível (tentativa {n}): {exc}")
            time.sleep(3)
    raise RuntimeError("não foi possível conectar ao banco")


# ---------------------------------------------------------------- storage
def salvar_foto(nome_arquivo, conteudo, content_type):
    if FOTOS_BUCKET:
        import boto3  # import tardio: só exige boto3 quando usa S3
        chave = f"fotos/{nome_arquivo}"
        boto3.client("s3", region_name=AWS_REGION).put_object(
            Bucket=FOTOS_BUCKET, Key=chave, Body=conteudo, ContentType=content_type
        )
        return f"s3://{FOTOS_BUCKET}/{chave}"
    os.makedirs("fotos", exist_ok=True)
    caminho = os.path.join("fotos", nome_arquivo)
    with open(caminho, "wb") as f:
        f.write(conteudo)
    return caminho


# ---------------------------------------------------------------- app
app = Flask(__name__)
application = app  # nome esperado pelo AWS Elastic Beanstalk


@app.before_request
def _inicio():
    g.t0 = time.time()


@app.after_request
def _acesso(resp):
    dur = round((time.time() - g.get("t0", time.time())) * 1000, 1)
    log.info("requisicao", extra={"extra_campos": {
        "metodo": request.method, "rota": request.path,
        "status": resp.status_code, "duracao_ms": dur}})
    return resp


PAGINA = """<!doctype html><html lang="pt-br"><head><meta charset="utf-8">
<title>Colheita — Cooperativa Colheita Viva</title>
<style>body{font-family:system-ui,sans-serif;margin:2rem;background:#f7f9f7;color:#1f2d27}
h1{color:#1f4e3d}table{border-collapse:collapse}td,th{padding:.4rem .8rem;border-bottom:1px solid #ccd}
th{background:#1f4e3d;color:#fff}.rod{margin-top:2rem;color:#667;font-size:.85rem}</style></head>
<body><h1>🍓 Colheita — Cooperativa Colheita Viva</h1>
<p>Produtos disponíveis para pedido:</p>
<table><tr><th>#</th><th>Produto</th><th>Produtor</th><th>Unidade</th><th>Preço</th><th>Estoque</th></tr>
{% for p in produtos %}<tr><td>{{p.id}}</td><td>{{p.nome}}</td><td>{{p.produtor}}</td>
<td>{{p.unidade}}</td><td>R$ {{'%.2f'|format(p.preco)}}</td><td>{{p.estoque}}</td></tr>{% endfor %}
</table><p class="rod">versão {{versao}} · servidor {{host}} · banco {{db}}</p></body></html>"""


@app.get("/")
def index():
    with engine.connect() as conn:
        produtos = conn.execute(text("SELECT * FROM produtos ORDER BY id")).mappings().all()
    produtos = [dict(p, preco=float(p["preco"])) for p in produtos]
    return render_template_string(PAGINA, produtos=produtos, versao=APP_VERSAO,
                                  host=socket.gethostname(), db=engine.dialect.name)


@app.get("/health")
def health():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        db_ok = True
    except Exception:  # noqa: BLE001
        db_ok = False
    corpo = {"status": "ok" if db_ok else "degradado", "versao": APP_VERSAO,
             "host": socket.gethostname(), "banco": engine.dialect.name,
             "uptime_s": int(time.time() - INICIO),
             "fotos": "s3" if FOTOS_BUCKET else "disco-local"}
    return jsonify(corpo), (200 if db_ok else 503)


@app.get("/api/produtos")
def listar_produtos():
    with engine.connect() as conn:
        linhas = conn.execute(text("SELECT * FROM produtos ORDER BY id")).mappings().all()
    return jsonify([dict(l, preco=float(l["preco"])) for l in linhas])


@app.post("/api/produtos")
def criar_produto():
    d = request.get_json(force=True)
    with engine.begin() as conn:
        novo_id = conn.execute(text("INSERT INTO produtos (nome, produtor, unidade, preco, estoque) "
                          "VALUES (:nome, :produtor, :unidade, :preco, :estoque) RETURNING id"),
                     dict(nome=d["nome"], produtor=d["produtor"],
                          unidade=d.get("unidade", "unidade"), preco=d["preco"],
                          estoque=d.get("estoque", 0))).scalar()
    return jsonify({"id": novo_id}), 201


@app.post("/api/produtos/<int:pid>/foto")
def enviar_foto(pid):
    arq = request.files.get("foto")
    if not arq:
        return jsonify({"erro": "envie o arquivo no campo 'foto'"}), 400
    destino = salvar_foto(f"produto-{pid}-{int(time.time())}-{arq.filename}",
                          arq.read(), arq.mimetype or "application/octet-stream")
    with engine.begin() as conn:
        conn.execute(text("UPDATE produtos SET foto = :f WHERE id = :id"), {"f": destino, "id": pid})
    return jsonify({"produto": pid, "foto": destino}), 201


@app.get("/api/pedidos")
def listar_pedidos():
    with engine.connect() as conn:
        linhas = conn.execute(text("SELECT * FROM pedidos ORDER BY id DESC LIMIT 200")).mappings().all()
    return jsonify([dict(l, total=float(l["total"])) for l in linhas])


@app.post("/api/pedidos")
def criar_pedido():
    d = request.get_json(force=True)
    qtd = int(d.get("quantidade", 1))
    with engine.begin() as conn:
        # Baixa de estoque atômica: o banco só desconta se ainda houver estoque.
        # (Ler o estoque e depois descontar permitia vender além do estoque
        # quando dois pedidos chegavam ao mesmo tempo.)
        prod = conn.execute(text("UPDATE produtos SET estoque = estoque - :q "
                                 "WHERE id = :id AND estoque >= :q RETURNING id, preco"),
                            {"q": qtd, "id": d["produto_id"]}).mappings().first()
        if not prod:
            atual = conn.execute(text("SELECT estoque FROM produtos WHERE id = :id"),
                                 {"id": d["produto_id"]}).scalar()
            if atual is None:
                return jsonify({"erro": "produto inexistente"}), 404
            return jsonify({"erro": "estoque insuficiente", "estoque": atual}), 409
        total = round(float(prod["preco"]) * qtd, 2)
        novo_id = conn.execute(text("INSERT INTO pedidos (cliente, produto_id, quantidade, total, criado_em) "
                          "VALUES (:c, :p, :q, :t, :ts) RETURNING id"),
                     dict(c=d.get("cliente", "anônimo"), p=prod["id"], q=qtd,
                          t=total, ts=datetime.now(timezone.utc).isoformat())).scalar()
    log.info("pedido criado", extra={"extra_campos": {"pedido": novo_id, "total": total}})
    return jsonify({"id": novo_id, "total": total}), 201


@app.delete("/api/pedidos/<int:pid>")
def apagar_pedido(pid):
    with engine.begin() as conn:
        n = conn.execute(text("DELETE FROM pedidos WHERE id = :id"), {"id": pid}).rowcount
    log.warning("pedido apagado", extra={"extra_campos": {"pedido": pid}})
    return ("", 204) if n else (jsonify({"erro": "pedido inexistente"}), 404)


@app.post("/api/exportar")
def exportar_pedidos():
    """Exporta os pedidos em JSON Lines particionado por data (dt=AAAA-MM-DD),
    formato pronto para consulta no Amazon Athena (Aula 13)."""
    with engine.connect() as conn:
        linhas = conn.execute(text(
            "SELECT p.id, p.cliente, p.produto_id, pr.nome AS produto, pr.produtor, "
            "p.quantidade, p.total, p.criado_em FROM pedidos p "
            "JOIN produtos pr ON pr.id = p.produto_id")).mappings().all()
    buf = io.StringIO()
    for l in linhas:
        buf.write(json.dumps(dict(l, total=float(l["total"])), ensure_ascii=False) + "\n")
    dia = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    chave = f"pedidos/dt={dia}/pedidos-{int(time.time())}.json"
    if not DADOS_BUCKET:
        return jsonify({"erro": "defina DADOS_BUCKET para exportar"}), 400
    import boto3
    boto3.client("s3", region_name=AWS_REGION).put_object(
        Bucket=DADOS_BUCKET, Key=chave, Body=buf.getvalue().encode())
    return jsonify({"exportados": len(linhas), "destino": f"s3://{DADOS_BUCKET}/{chave}"}), 201


init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8000")))
