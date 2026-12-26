---
marp: true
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
  /* fim-animacoes */
---

<!-- secao: Abertura -->
<!-- _class: abertura -->
<!-- _header: '' -->
<!-- _footer: '' -->
<!-- _paginate: false -->

![bg](../docs/img/fundo-abertura.svg)

![logo-abertura](../docs/img/unifaat/logo-unifaat-branco.png)

# Implementação de Servidores em Nuvem

## Aula 01 — Kickoff

**Operação Colheita na Nuvem**

Prof. Alexandre Tavares · UniFAAT · 2027-1

![w:240 QR Code desta aula no GitHub](img/qr-aula.png)
Abra esta aula no GitHub

![icone-capa](../docs/img/aws/ec2.svg) ![icone-capa](../docs/img/aws/s3.svg) ![icone-capa](../docs/img/aws/iam.svg) ![icone-capa](../docs/img/aws/rds.svg) ![icone-capa](../docs/img/aws/ebs.svg) ![icone-capa](../docs/img/aws/vpc.svg)

---

# Combinados da disciplina

![w:940 center](img/combinados.svg)

* Tudo o que você construir vai para **um** repositório seu: `unifaat_infra_portifolio`
* Entrega de cada TF: **PR** neste repositório com **apenas** `entregas/aula-XX/SEU-RA/entrega.md`
* Nuvem: **AWS Academy Learner Lab** (crédito único para o semestre!)
* IA é bem-vinda, **com revisão humana** e declarada na entrega

---

<!-- secao: Episódio -->
<!-- _class: episodio -->

# Episódio 1: "O servidor embaixo da mesa"

A **Cooperativa Colheita Viva** reúne 120 produtores de Atibaia: morango, flores, hortaliças, mel.

Vende pela internet com o **Colheita**, que roda num **PC de 2016 embaixo de uma mesa**.

- Festa do Morango: **9 horas fora do ar** no dia de maior venda
- Queda de energia: banco **corrompido**, último backup bom com **11 dias**
- Backup = **pendrive** que o tesoureiro leva para casa "quando lembra"

> "Quero tudo na nuvem, quero recriar em uma hora se sumir, e quero um assistente de IA — que não apague nada." — Diretoria

---

# O cenário atual

O "servidor embaixo da mesa" e onde ele falha

![w:910 center](img/cenario-atual.svg)

---

# Vocês são o Squad de Infraestrutura

| Aula | O que a cooperativa ganha |
|:-:|---|
| 02–05 | Servidor na nuvem, discos e backups, rede segura, controle de acesso |
| 06–07 | Tudo como código, recriável em minutos |
| 08–09 | App empacotado em contêiner e orquestrado |
| 10–11 | Assistente de IA **isolado, governado e auditado** |
| 12–13 | Plataforma gerenciada, banco gerenciado, relatórios de vendas |
| 14 | Monitoramento, alarmes e custos |
| **15** | **Go-live no AWS Learner Lab (em casa) + prova teórica** |

---

# Onde vamos chegar

Arquitetura-alvo da Colheita no AWS Learner Lab

![w:830 center](img/arquitetura-alvo.svg)

---

<!-- secao: Nuvem -->
# O que é computação em nuvem? (NIST SP 800-145)

1) **Autoatendimento sob demanda** — você cria recursos sem pedir a ninguém
2) **Amplo acesso pela rede** — via internet, APIs, qualquer dispositivo
3) **Pool de recursos** — hardware compartilhado entre muitos clientes (multi-tenant)
4) **Elasticidade rápida** — cresce na Festa do Morango, encolhe na segunda-feira
5) **Serviço medido** — paga pelo que usa (por segundo, por GB, por requisição)

> Se falta uma dessas características, é "hospedagem", não nuvem.

---

# Modelos de implantação

| Modelo | O que é | Exemplo |
|---|---|---|
| **Nuvem pública** | Infraestrutura de um provedor, compartilhada | AWS, Azure, Google Cloud |
| **Nuvem privada** | Nuvem para uma única organização | OpenStack num datacenter próprio |
| **Híbrida** | Pública + privada/on-premises integradas | ERP local + loja na AWS |
| **Comunitária** | Compartilhada por organizações com interesse comum | Nuvem de governo |

A cooperativa vai para **nuvem pública** — não tem datacenter nem equipe para operar um.

---

# Modelos de serviço: quem gerencia o quê?

On-premises × IaaS × PaaS × SaaS

![w:840 center](img/modelos-servico.svg)

---

<style scoped>section { font-size: 28px; }</style>

# IaaS × PaaS × SaaS na prática

| | **IaaS** | **PaaS** | **SaaS** |
|---|---|---|---|
| Você recebe | VM, disco, rede | Plataforma para rodar seu código | Software pronto |
| Você cuida de | SO, patches, runtime, app, dados | App e dados | Configuração e dados |
| Exemplo AWS | EC2, EBS, VPC | Elastic Beanstalk, RDS | Amazon WorkMail |
| Controle | **Alto** | Médio | Baixo |
| Esforço operacional | **Alto** | Médio | Baixo |
| Na Colheita | Aulas 02–05 | Aula 12 | E-mail da cooperativa |

![icone](../docs/img/aws/ec2.svg) ![icone](../docs/img/aws/ebs.svg) ![icone](../docs/img/aws/vpc.svg) ![icone](../docs/img/aws/beanstalk.svg)

---

# Responsabilidade compartilhada (AWS)

* **AWS: segurança DA nuvem** — prédios, hardware, hipervisor, rede global
* **Cliente: segurança NA nuvem** — dados, IAM, SO das VMs, firewall, criptografia

> Se você deixar um bucket S3 público com os CPFs dos clientes, **a culpa é sua**, não da AWS.

Quanto mais "gerenciado" o serviço, mais a linha sobe para o lado do provedor.

![icone](../docs/img/aws/iam.svg) ![icone](../docs/img/aws/s3.svg)

---

# Infraestrutura global da AWS

* **Região**: área geográfica com vários datacenters (`us-east-1`, `sa-east-1`)
* **Zona de disponibilidade (AZ)**: um ou mais datacenters isolados dentro da região, com energia e rede próprias
* **Edge locations**: pontos de presença para CDN (CloudFront) e DNS (Route 53)

Regra de ouro: **produção em pelo menos 2 AZs**. Uma AZ pode cair; duas ao mesmo tempo é raríssimo.

Escolha de região: latência, preço, serviços disponíveis, **LGPD/soberania de dados**.

![icone](../docs/img/aws/route53.svg)

---

# Como a nuvem cobra

| Modelo | Como funciona | Quando usar |
|---|---|---|
| **Sob demanda** | Por segundo/hora, sem compromisso | Laboratórios, cargas imprevisíveis |
| **Savings Plans / Reservadas** | Compromisso de 1–3 anos, até ~70% off | Carga estável |
| **Spot** | Capacidade ociosa, até ~90% off, pode ser interrompida | Lotes, processamento tolerante a falhas |

CAPEX (comprar o PC) → **OPEX** (pagar pelo uso).

> No Learner Lab o crédito é fixo: recurso esquecido ligado = projeto final em risco.

---

<!-- secao: Ferramentas -->
# AWS Academy Learner Lab

* Conta AWS **real** com crédito fixo para o semestre, região **`us-east-1`**
* Sessão de **4 h**: ao expirar, EC2 é **parada** e as credenciais mudam
* **Não** cria usuários nem roles do IAM → use **`LabRole`** / **`LabInstanceProfile`**
* Chave SSH pronta: **`vockey`**
* Recursos **persistem** entre sessões → **destrua ao fim de cada lab**

Guia completo: `docs/learner-lab.md`

![icone](../docs/img/aws/ec2.svg) ![icone](../docs/img/aws/iam.svg)

---

# Os dois repositórios

| Repositório | Dono | Conteúdo |
|---|---|---|
| `unifaat_infra_portifolio` | **Você** (público) | Todo o código e documentação, pasta `aula-XX/` |
| `implementServ2027_1` (fork) | Professor | Só `entregas/aula-XX/SEU-RA/entrega.md` via PR |

Título do PR: `[Aula 01] RA: 2027101234`

> PR que altera qualquer arquivo fora de `entregas/` é **bloqueado automaticamente**.

---

# Metodologia: Spec-Driven + IA responsável

Da spec à evidência: a IA escreve, a ferramenta verifica, o humano decide

![w:1152 center](img/fluxo-spec-driven.svg)

* Toda infraestrutura começa com uma **spec**: o quê, por quê, custo, segurança
* Código gerado por IA é **rascunho**
* Agentes que executam comandos rodam **em sandbox** (Aula 10)

---

<!-- secao: Docker -->
# Por que Docker já na Aula 01?

* O Colheita precisa de **Python 3.12 + bibliotecas** certas para rodar
* Cada um de vocês tem um sistema diferente: Windows, macOS, Linux…
* Clássico: **"na minha máquina funciona"**
* Com Docker, todo mundo roda **o mesmo ambiente**: só precisa instalar o Docker
* A **mesma imagem** vai rodar depois na EC2 e no Kubernetes

> Hoje usamos Docker como **ferramenta**. Na Aula 08 aprofundamos: Dockerfile, Compose e Amazon ECR.

![icone](../docs/img/aws/ec2.svg) ![icone](../docs/img/aws/ecr.svg)

---

# Docker: Dockerfile, imagem, contêiner e registry

Do Dockerfile ao contêiner

![w:1110 center](img/docker-fluxo.svg)

---

# Contêiner × máquina virtual

| | Máquina virtual (Aula 02: EC2) | Contêiner (Aulas 08–09) |
|---|---|---|
| O que isola | Um **computador inteiro**, com SO próprio | Um **processo**, com arquivos e rede próprios |
| Kernel | Próprio (hipervisor no meio) | **Compartilhado** com o host |
| Tamanho | GBs | MBs |
| Sobe em | Minutos | Segundos |
| Quantos por servidor | Poucos | Dezenas |

Não é um contra o outro: na nuvem, contêineres **rodam dentro de VMs**.

![icone](../docs/img/aws/ec2.svg)

---

# Os comandos de hoje

Cada comando leva o Colheita de um estado para o próximo

![w:1152 center](img/comandos-docker.svg)

---

# Cuidado: o contêiner é descartável

* `docker stop` + `docker start` → os pedidos **continuam lá**
* `docker rm` + `docker run` → contêiner novo, **banco zerado**
* O SQLite do Colheita mora **dentro** do contêiner: apagou, perdeu

É o mesmo problema do servidor embaixo da mesa, em miniatura: **dados presos a uma máquina**.

> Guarde para o diagnóstico. A solução vem ao longo do semestre: **S3** para arquivos (Aula 03), volumes (Aula 08) e **RDS** (Aula 12).

![icone](../docs/img/aws/s3.svg) ![icone](../docs/img/aws/rds.svg)

---

<!-- secao: Prática -->
# Laboratório de hoje

1) Criar o `unifaat_infra_portifolio` com a estrutura padrão
2) Fazer fork da disciplina
3) Entrar no Learner Lab e configurar a **AWS CLI**
4) Instalar o **Docker**, rodar o **Colheita** em contêiner e simular a Festa do Morango
5) Escrever o **diagnóstico** do cenário atual

👉 `aula-01/laboratorio.md`

---

# TF da Aula 01

**Diagnóstico do cenário atual da Colheita**

* `docs/diagnostico.md`: componentes, riscos, impacto, requisitos
* Matriz de responsabilidade: cada componente em IaaS, PaaS ou SaaS
* Evidência da AWS CLI (`sts get-caller-identity`) e do Colheita rodando
* Entrega: PR com `entregas/aula-01/SEU-RA/entrega.md`

**Prazo:** 1 semana (até 23h59 da véspera da próxima aula)

---

<!-- _class: capa -->
<!-- _header: '' -->

# Próxima aula

## Virtualização e EC2

**"Tirando o PC da sala dos fundos"**

Leia o **TA da Aula 02** antes de vir.

![logo-final](../docs/img/unifaat/logo-unifaat-branco.png)
