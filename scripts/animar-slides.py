"""Aplica o tema UniFAAT, as animações, os fragmentos e os ícones AWS aos decks Marp. Idempotente.

Segue o modelo de apresentação do curso de Arquitetura de Solução (mesmo tema, mesmas
animações, mesma navegação), com os ícones dos serviços AWS citados em cada slide.

Uso (na raiz do repositório):
    python3 scripts/animar-slides.py aula-*/aula-*.md
Depois, gere o HTML na raiz (o marp.config.mjs embute e anima os diagramas e monta o
índice; o "</dev/null" evita que o Marp fique esperando a entrada padrão em scripts):
    npx @marp-team/marp-cli aula-XX/aula-XX.md -o aula-XX/aula-XX.html --allow-local-files </dev/null

O que faz:
  - reescreve todo o front matter com o tema UniFAAT (cores e fonte de www.unifaat.com.br,
    logo no canto superior de cada slide, rodapé da disciplina);
  - a capa do primeiro slide vira a abertura (<!-- _class: abertura -->): fundo escuro com o
    feixe de ondas de docs/img/fundo-abertura.svg (scripts/gerar-fundo-abertura.py), logo
    branco no alto e os ícones dos serviços principais da aula;
  - nas outras capas (<!-- _class: capa -->), esconde o logo do cabeçalho e põe o logo branco;
  - (o QR Code do primeiro slide vem de scripts/gerar-qrcodes.py; aqui fica só o estilo)
  - na abertura, o logo (![logo-abertura]) surge, brilha e tem um raio de luz no contorno;
  - no último slide (capa), põe o logo grande animado à direita (![logo-final]), com um raio
    de luz contornando o cartão, no lugar do logo pequeno do topo;
  - em cada slide comum, os ícones dos serviços AWS citados (docs/img/aws) vão para o fim do
    slide (no CSS, ficam no alto, ao lado do logo; no fim, não ocupam o lugar do subtítulo);
  - em slides comuns, troca '- item' por '* item' e '1. item' por '1) item' fora de blocos
    de código: no Marp, '*' e '1)' viram fragmentos (aparecem um a um).
As seções do índice e do rodapé vêm dos comentários <!-- secao: Nome --> no início do slide.
"""
import re
import sys
from collections import Counter

SERVICOS = [  # (regex, ícone) na ordem de prioridade
    (r"\bEC2\b(?! Auto Scaling)", "ec2"), (r"Auto Scaling|\bASG\b", "auto-scaling"),
    (r"\bEBS\b", "ebs"), (r"Glacier", "glacier"), (r"\bS3\b", "s3"),
    (r"\bVPC\b", "vpc"), (r"\bIAM\b", "iam"), (r"\bRDS\b|Aurora", "rds"),
    (r"Beanstalk", "beanstalk"), (r"\bECR\b", "ecr"), (r"\bEKS\b", "eks"),
    (r"\bECS\b", "ecs"), (r"Fargate", "fargate"), (r"Athena", "athena"),
    (r"\bGlue\b", "glue"), (r"CloudWatch", "cloudwatch"), (r"\bSNS\b", "sns"),
    (r"CloudTrail", "cloudtrail"),
    (r"Systems Manager|Parameter Store|Session Manager|\bSSM\b", "ssm"),
    (r"Bedrock", "bedrock"), (r"SageMaker", "sagemaker"), (r"Rekognition", "rekognition"),
    (r"\bLambda\b", "lambda"), (r"Load Balancer|\bALB\b|\bELB\b", "elb"),
    (r"Cost Explorer", "cost-explorer"), (r"\bBudgets\b", "budgets"),
    (r"Verified Permissions", "verified-permissions"), (r"Route 53", "route53"),
    (r"\bKMS\b", "kms"), (r"Secrets Manager", "secrets-manager"), (r"AWS Config", "config"),
    (r"Fault Injection", "fis"), (r"Compute Optimizer", "compute-optimizer"),
    (r"Well-Architected", "well-architected"), (r"EventBridge", "eventbridge"),
    (r"GuardDuty", "guardduty"), (r"Security Hub", "security-hub"),
]
MAX_ICONES = 4
CAMINHO = "../docs/img/aws/{}.svg"

FRONT = r"""marp: true
theme: default
paginate: true
transition: fade
lang: pt-BR
header: '![h:34](../docs/img/unifaat/logo-unifaat.png)'
footer: "Implementação de Servidores em Nuvem — UniFAAT 2027-1 | Prof. Alexandre Tavares"
style: |
  @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap');
  /* tema-unifaat */
  section {
    font-family: "Montserrat", "Segoe UI", "Helvetica Neue", Arial, sans-serif;
    font-size: 30px;
    color: #1f2d3a;
    background: #ffffff;
    padding: 84px 64px 64px;
    border-bottom: 10px solid #00365d;
  }
  /* texto no padrão do modelo: título escuro de peso médio e sem filete, subtítulo cinza,
     acento (#21699e) só em destaques, marcadores e números; conteúdo a partir do alto */
  section:not(.capa):not(.destaque):not(.abertura) { place-content: start !important; }
  header { left: auto; right: 48px; top: 20px; }
  h1 { color: #00365d; font-weight: 500; letter-spacing: -0.03em; line-height: 1.08; font-size: 1.45em; margin: 0 0 0.6em; padding: 0; border: none; }
  h1 + p, h1 + h2 { color: #5b6b78; font-size: 0.8em; font-weight: 500; line-height: 1.45; letter-spacing: 0; margin: -0.3em 0 0.9em; }
  h2 { color: #21699e; font-weight: 600; letter-spacing: -0.01em; }
  h3 { color: #00365d; font-weight: 600; }
  strong { color: #00365d; font-weight: 600; }
  ol > li > strong:first-child { color: #21699e; }
  ul, ol { padding-left: 1.2em; }
  li { line-height: 1.4; }
  li + li { margin-top: 0.3em; }
  ul > li::marker { color: #21699e; font-size: 0.8em; }
  ol { list-style: decimal-leading-zero; }
  ol > li::marker { color: #21699e; font-weight: 500; font-variant-numeric: tabular-nums; }
  a { color: #21699e; }
  table { font-size: 0.8em; border-collapse: collapse; }
  table th, table td { border: 0; text-align: left; padding: 8px 18px 8px 0; background: transparent; }
  table th { color: #00365d; font-weight: 600; border-bottom: 2px solid #00365d; }
  table td { border-bottom: 1px solid #00365d1f; font-variant-numeric: tabular-nums; }
  table tr, table tr:nth-child(2n) { background: transparent; }
  table td:first-child { color: #21699e; font-weight: 600; }
  code { font-family: "JetBrains Mono", "Cascadia Mono", Consolas, ui-monospace, monospace; font-size: 0.8em; padding: 0.12em 0.4em; border-radius: 4px; background: #e7edf1; color: #00365d; }
  pre { font-size: 0.68em; border-left: 5px solid #00365d; }
  pre code { font-size: 1em; padding: 0; background: transparent; }
  blockquote { border-left: 3px solid #21699e; background: transparent; color: #182835; padding: 2px 0 2px 20px; font-style: normal; font-weight: 500; }
  img[alt~="center"] { display: block; margin: 0 auto; }
  footer { font-size: 12px; color: #5b6b7a; }
  section::after { color: #5b6b7a; font-size: 13px; }
  section.capa { background: linear-gradient(135deg, #022643 0%, #00365d 55%, #21699e 100%); color: #fff; justify-content: center; border-bottom: none; }
  section.capa h1 { color: #fff; font-size: 1.6em; }
  section.capa h2 { color: #a9d9ec; }
  section.capa strong, section.capa p { color: #f2f6f9; }
  section.capa footer, section.capa::after { color: #c9d9e6; }
  section.abertura { background: #0d1722; color: #fff; place-content: start !important; padding: 72px 96px 56px; border-bottom: none; }
  section.abertura h1 { color: #f4f7fa; border: none; font-size: 2.3em; font-weight: 600; letter-spacing: -0.02em; line-height: 1.05; margin: 46px 0 14px; padding: 0; }
  section.abertura h2 { color: #a9d9ec; font-weight: 600; font-size: 1em; margin: 0 0 26px; animation: sobe .8s .5s ease-out both; }
  section.abertura p { color: #c9d9e6; font-size: .8em; margin: 4px 0; }
  section.abertura strong { color: #fff; }
  /* QR Code da aula no primeiro slide (scripts/gerar-qrcodes.py) */
  section.abertura p:has(> img[src$="qr-aula.png"]) { position: absolute; right: 96px; top: 392px; width: 240px; margin: 0; padding: 0 0 14px; background: #fff; border-radius: 12px; color: #00365d; font-size: 16px; font-weight: 600; line-height: 1.2; text-align: center; }
  section.abertura img[src$="qr-aula.png"] { display: block; margin: 0 auto; border-radius: 12px; }
  section.abertura img[src$="qr-aula.png"] + br { display: none; }
  section.episodio { background: #f3f7fa; border-left: 18px solid #21699e; }
  section.episodio h1 { color: #00365d; }
  section.destaque { background: #00365d; color: #fff; justify-content: center; text-align: center; border-bottom: none; }
  section.destaque h1 { color: #fff; font-size: 1.45em; }
  section.destaque h1 + p { color: #fff; font-size: 1.15em; margin-top: 0; }
  section.destaque strong { color: #a9d9ec; }
  section.destaque p { font-size: 1.15em; }
  section.destaque footer, section.destaque::after { color: #c9d9e6; }
  /* fim-tema-unifaat */
  /* animacoes */
  /* Seguem o modelo de apresentação adotado: títulos palavra por palavra saindo do
     desfoque; conteúdo subindo em sequência; diagramas que se desenham. As palavras
     dos títulos e os diagramas dentro do slide vêm do marp.config.mjs. */
  @keyframes palavra { from { opacity: 0; transform: translateY(.42em); filter: blur(7px); } to { opacity: 1; transform: none; filter: none; } }
  @keyframes sobe { from { opacity: .0; transform: translateY(14px); } to { opacity: 1; transform: none; } }
  @keyframes aparece { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: none; } }
  @keyframes traca { from { stroke-dasharray: 1; stroke-dashoffset: 1; opacity: 0; } 12% { opacity: 1; } to { stroke-dasharray: 1; stroke-dashoffset: 0; opacity: 1; } }
  @keyframes flui { to { stroke-dashoffset: -24; } }
  @keyframes revela { from { opacity: 0; clip-path: inset(0 100% 0 0); } to { opacity: 1; clip-path: inset(0 0 0 0); } }
  h1 .pal { display: inline-block; animation: palavra .9s cubic-bezier(.22,1,.36,1) both; animation-delay: calc(.05s + var(--p, 0) * 70ms); }
  h2 { animation: sobe .6s .25s ease-out both; }
  section > p, blockquote, pre { animation: sobe .6s .35s ease-out both; }
  tbody tr:nth-child(1), ul > li:nth-child(1), ol > li:nth-child(1) { --r: 1; }
  tbody tr:nth-child(2), ul > li:nth-child(2), ol > li:nth-child(2) { --r: 2; }
  tbody tr:nth-child(3), ul > li:nth-child(3), ol > li:nth-child(3) { --r: 3; }
  tbody tr:nth-child(4), ul > li:nth-child(4), ol > li:nth-child(4) { --r: 4; }
  tbody tr:nth-child(5), ul > li:nth-child(5), ol > li:nth-child(5) { --r: 5; }
  tbody tr:nth-child(6), ul > li:nth-child(6), ol > li:nth-child(6) { --r: 6; }
  tbody tr:nth-child(7), ul > li:nth-child(7), ol > li:nth-child(7) { --r: 7; }
  tbody tr:nth-child(8), ul > li:nth-child(8), ol > li:nth-child(8) { --r: 8; }
  tbody tr:nth-child(9), ul > li:nth-child(9), ol > li:nth-child(9) { --r: 9; }
  tbody tr:nth-child(10), ul > li:nth-child(10), ol > li:nth-child(10) { --r: 10; }
  tbody tr:nth-child(11), ul > li:nth-child(11), ol > li:nth-child(11) { --r: 11; }
  tbody tr:nth-child(12), ul > li:nth-child(12), ol > li:nth-child(12) { --r: 12; }
  tbody tr:nth-child(13), ul > li:nth-child(13), ol > li:nth-child(13) { --r: 13; }
  tbody tr:nth-child(14), ul > li:nth-child(14), ol > li:nth-child(14) { --r: 14; }
  tbody tr:nth-child(15), ul > li:nth-child(15), ol > li:nth-child(15) { --r: 15; }
  tbody tr, ul > li:not([data-bespoke-marp-fragment]), ol > li:not([data-bespoke-marp-fragment]) { animation: sobe .5s ease-out both; animation-delay: calc(.3s + var(--r, 0) * 80ms); }
  img[alt~="center"] { animation: revela 1.1s .2s cubic-bezier(.22,1,.36,1) both; }
  svg.diagrama { display: block; margin: 0 auto; height: auto; }
  svg.diagrama .dg-item { transform-box: fill-box; animation: aparece .5s ease-out both; animation-delay: calc(.25s + min(var(--i), 40) * 25ms); }
  svg.diagrama .dg-traco { animation: traca .8s ease-out both; animation-delay: calc(.25s + min(var(--i), 40) * 25ms); }
  svg.diagrama .dg-fluxo { animation: aparece .5s ease-out both, flui 1.4s linear infinite; animation-delay: calc(.25s + min(var(--i), 40) * 25ms), 0s; }
  li[data-bespoke-marp-fragment] { transition: opacity .5s ease, transform .5s cubic-bezier(.22,1,.36,1), filter .5s ease; }
  li[data-bespoke-marp-fragment=inactive] { visibility: visible !important; opacity: 0; transform: translateY(14px); filter: blur(4px); }
  @media print { *, *::before, *::after { animation: none !important; transition: none !important; } }
  @media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation: none !important; transition: none !important; } }
  /* ícones dos serviços AWS citados no slide: no alto, à esquerda do logo */
  p:has(> img[alt~="icone"]) { position: absolute; top: 14px; right: 178px; margin: 0; animation: none; z-index: 6; }
  img[alt~="icone"] { height: 36px; margin-left: 8px; border-radius: 6px; animation: aparece .5s .6s ease-out both; }
  p:has(> img[alt~="icone-capa"]) { margin-top: 30px; animation: sobe .8s .8s ease-out both; }
  img[alt~="icone-capa"] { height: 52px; margin-right: 10px; background: #fff; border-radius: 10px; padding: 4px; }
  /* logo final (![logo-final]): à direita da capa, entra girando e um raio de luz corre pela borda */
  @property --raio { syntax: "<angle>"; inherits: false; initial-value: 0deg; }
  @keyframes logo-entra { from { opacity: 0; transform: translateY(-50%) scale(.6) rotate(-8deg); filter: blur(10px); } to { opacity: 1; transform: translateY(-50%); filter: none; } }
  @keyframes logo-flutua { 0%, 100% { translate: 0 0; } 50% { translate: 0 -8px; } }
  @keyframes logo-brilha { 0%, 100% { filter: drop-shadow(0 0 4px rgba(26,183,226,.35)); } 50% { filter: drop-shadow(0 0 18px rgba(26,183,226,.9)); } }
  @keyframes raio-gira { to { --raio: 360deg; } }
  p:has(> img[alt~="logo-final"]) { position: absolute; right: 80px; top: 50%; margin: 0; transform: translateY(-50%); padding: 34px 40px; border-radius: 26px; isolation: isolate; background: rgba(2,38,67,.55); animation: logo-entra 1.1s .5s cubic-bezier(.22,1,.36,1) both; }
  p:has(> img[alt~="logo-final"])::before { content: ""; position: absolute; inset: 0; z-index: -1; border-radius: inherit; padding: 3px; background: conic-gradient(from var(--raio), transparent 0 62%, rgba(26,183,226,.25) 72%, #1AB7E2 84%, #fff 90%, transparent 96%); -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0); -webkit-mask-composite: xor; mask: linear-gradient(#000 0 0) content-box exclude, linear-gradient(#000 0 0); animation: raio-gira 3s 1.4s linear infinite; }
  p:has(> img[alt~="logo-final"])::after { content: ""; position: absolute; inset: -14px; z-index: -2; border-radius: 34px; background: conic-gradient(from var(--raio), transparent 0 70%, rgba(26,183,226,.45) 86%, transparent 96%); filter: blur(16px); animation: raio-gira 3s 1.4s linear infinite; }
  section.capa:has(img[alt~="logo-final"]) > :is(h1, h2, h3, p, ul, ol):not(:has(> img[alt~="logo-final"])) { max-width: 590px; }
  img[alt~="logo-final"] { display: block; height: 120px; animation: logo-flutua 4s 1.6s ease-in-out infinite, logo-brilha 3s 1.6s ease-in-out infinite; }
  /* logo da abertura (![logo-abertura]): surge no lugar, brilha e um raio de luz contorna o cartão */
  @keyframes logo-surge { from { opacity: 0; transform: scale(.7); filter: blur(8px); } to { opacity: 1; transform: none; filter: none; } }
  p:has(> img[alt~="logo-abertura"]) { display: inline-block; position: relative; margin: 0; padding: 12px 18px; border-radius: 16px; isolation: isolate; background: rgba(2,38,67,.45); animation: logo-surge 1s .2s cubic-bezier(.22,1,.36,1) both; }
  p:has(> img[alt~="logo-abertura"])::before { content: ""; position: absolute; inset: 0; z-index: -1; border-radius: inherit; padding: 2px; background: conic-gradient(from var(--raio), transparent 0 62%, rgba(26,183,226,.25) 72%, #1AB7E2 84%, #fff 90%, transparent 96%); -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0); -webkit-mask-composite: xor; mask: linear-gradient(#000 0 0) content-box exclude, linear-gradient(#000 0 0); animation: raio-gira 3s 1.2s linear infinite; }
  p:has(> img[alt~="logo-abertura"])::after { content: ""; position: absolute; inset: -10px; z-index: -2; border-radius: 22px; background: conic-gradient(from var(--raio), transparent 0 70%, rgba(26,183,226,.45) 86%, transparent 96%); filter: blur(12px); animation: raio-gira 3s 1.2s linear infinite; }
  img[alt~="logo-abertura"] { display: block; height: 64px; animation: logo-brilha 3s 1.2s ease-in-out infinite; }
  /* fim-animacoes */"""

LOGO_CAPA = "![h:64](../docs/img/unifaat/logo-unifaat-branco.png)"
LOGO_ABERTURA = "![logo-abertura](../docs/img/unifaat/logo-unifaat-branco.png)"
LOGO_FINAL = "![logo-final](../docs/img/unifaat/logo-unifaat-branco.png)"
FUNDO_ABERTURA = "![bg](../docs/img/fundo-abertura.svg)"
DIRETIVAS_ABERTURA = "<!-- _class: abertura -->\n<!-- _header: '' -->\n<!-- _footer: '' -->\n<!-- _paginate: false -->"
LINHA_ICONES = re.compile(r"\n*!\[icone(?:-capa)?\]\([^)]*\)(?: !\[icone(?:-capa)?\]\([^)]*\))*[ \t]*(?=\n|$)")


def sem_codigo(texto):
    texto = re.sub(r"<!-- *\nNotas do profes[s]or\n.*?-->", "", texto, flags=re.S)  # notas não geram ícones
    return re.sub(r"```.*?```", "", texto, flags=re.S)


def servicos(texto):
    t = sem_codigo(texto)
    achados = []
    for rx, ic in SERVICOS:
        m = re.search(rx, t)
        if m:
            achados.append((m.start(), ic))
    return [ic for _, ic in sorted(achados)]


def contar(texto):
    t = sem_codigo(texto)
    return Counter({ic: len(re.findall(rx, t)) for rx, ic in SERVICOS if re.search(rx, t)})


def fragmentar(slide):
    saida, codigo = [], False
    for linha in slide.split("\n"):
        if linha.lstrip().startswith("```"):
            codigo = not codigo
        elif not codigo:
            linha = re.sub(r"^(\s*)- ", r"\1* ", linha)
            linha = re.sub(r"^(\s*)(\d+)\. ", r"\1\2) ", linha)
        saida.append(linha)
    return "\n".join(saida)


def com_icones(slide, icones, alt):
    if not icones:
        return slide
    linha = " ".join(f"![{alt}]({CAMINHO.format(ic)})" for ic in icones)
    return slide.rstrip("\n") + "\n\n" + linha + "\n"


def capa(slide):
    if "<!-- _header: '' -->" not in slide:
        slide = slide.replace("<!-- _class: capa -->", "<!-- _class: capa -->\n<!-- _header: '' -->", 1)
    if "![logo-final]" in slide:  # o logo grande à direita substitui o logo pequeno do topo
        slide = slide.replace(LOGO_CAPA + "\n\n", "")
    elif LOGO_CAPA not in slide:
        slide = re.sub(r"^(# .*)$", LOGO_CAPA + "\n\n" + r"\1", slide, count=1, flags=re.M)
    return slide


def abertura(slide):
    if "_class: abertura" not in slide:
        slide = slide.replace("<!-- _header: '' -->\n", "", 1)
        slide = slide.replace("<!-- _class: capa -->", DIRETIVAS_ABERTURA + "\n\n" + FUNDO_ABERTURA, 1)
    slide = slide.replace(LOGO_CAPA, LOGO_ABERTURA)  # logo animado, com raio de luz
    if LOGO_ABERTURA not in slide:
        slide = re.sub(r"^(# .*)$", LOGO_ABERTURA + "\n\n" + r"\1", slide, count=1, flags=re.M)
    return slide


def processar(caminho):
    texto = open(caminho, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n", texto, flags=re.S)
    corpo = texto[m.end():]

    slides, atual, codigo = [], [], False
    for linha in corpo.split("\n"):
        if linha.startswith("```"):
            codigo = not codigo
        if linha == "---" and not codigo:
            slides.append("\n".join(atual))
            atual = []
        else:
            atual.append(linha)
    slides.append("\n".join(atual))
    slides = [LINHA_ICONES.sub("", s) for s in slides]  # tira os ícones antigos

    principais = [ic for ic, _ in contar("\n".join(slides)).most_common(6)]
    novos = []
    for i, s in enumerate(slides):
        if i == 0 and ("_class: capa" in s or "_class: abertura" in s):
            novos.append(com_icones(abertura(s), principais, "icone-capa"))
        elif "_class: capa" in s:
            if i == len(slides) - 1 and "![logo-final]" not in s:  # último slide: logo animado à direita
                s = s.rstrip("\n") + "\n\n" + LOGO_FINAL + "\n"
            novos.append(capa(s))
        elif "_class: episodio" in s:
            novos.append(s)
        else:
            novos.append(com_icones(fragmentar(s), servicos(s)[:MAX_ICONES], "icone"))
    open(caminho, "w", encoding="utf-8").write("---\n" + FRONT + "\n---\n" + "\n---\n".join(novos))
    print(caminho, "capa:", ",".join(principais))


for arquivo in sys.argv[1:]:
    processar(arquivo)
