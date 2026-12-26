# Implementação de Servidores em Nuvem — UniFAAT 2027-1

**Curso:** Análise e Desenvolvimento de Sistemas (ADS) — 3º semestre
**Disciplina:** Implementação de Servidores em Nuvem
**Professor:** Alexandre Tavares
**Instituição:** Centro Universitário UniFAAT — Atibaia/SP
**Semestre:** 2027-1
**Carga horária:** 80 horas, sendo 60 horas em 15 aulas presenciais de 4 horas e 20 horas de atividades em casa (TAs e TFs)
**Ambiente de nuvem:** AWS Academy **Learner Lab** (região `us-east-1`)

---

## A narrativa: Operação Colheita na Nuvem

![Cenário atual](aula-01/img/cenario-atual.svg)

A **Cooperativa Colheita Viva** reúne 120 pequenos produtores da região de Atibaia: morangos, flores, hortaliças, mel e geleias. Há cinco anos ela vende pela internet com o **Colheita**, um sistema de pedidos escrito em Python por um sobrinho de um dos cooperados.

O Colheita roda num **PC de 2016 que fica embaixo de uma mesa na sala dos fundos**. O banco é um arquivo SQLite. As fotos dos produtos ficam numa pasta do disco. O backup é um pendrive que o Seu Joaquim, tesoureiro, leva para casa às sextas-feiras, quando lembra.

Na última **Festa do Morango** o site recebeu dez vezes o acesso normal e **ficou 9 horas fora do ar** no sábado, o dia de maior venda do ano. Duas semanas depois, uma queda de energia corrompeu o banco: o último backup bom tinha 11 dias. A cooperativa perdeu pedidos, dinheiro e a confiança de clientes.

A diretoria tomou três decisões:

1. **Migrar o Colheita para a nuvem (AWS)** até o fim do semestre, com custo controlado.
2. Exigir que **toda a infraestrutura seja reproduzível**: "se o servidor sumir, quero tudo de volta em uma hora, sem depender de ninguém".
3. Criar o **Assistente Colheita**, um agente de IA que responde aos produtores sobre estoque e pedidos. O tesoureiro aceitou com uma condição: *"esse robô não pode apagar nada, não pode ver a senha do banco e eu quero saber tudo o que ele fez"*.

**Você faz parte do Squad de Infraestrutura contratado pela cooperativa.** Cada aula resolve um pedaço do problema. No fim, você faz o **go-live**, em casa: a Colheita completa rodando no **AWS Learner Lab**, construída do zero a partir do seu repositório e apresentada à "diretoria" numa gravação. Na **Aula 15** vem a **prova teórica**, sobre o que você construiu.

![Jornada](docs/img/jornada.svg)

### Onde vamos chegar

![Arquitetura-alvo](docs/img/arquitetura-alvo.svg)

| Problema de hoje | Solução ao final do curso | Aula |
|---|---|:---:|
| PC embaixo da mesa, ponto único de falha | EC2 em VPC própria, depois PaaS com Auto Scaling em 2 AZs | 02, 04, 12 |
| Fotos e backup no disco/pendrive | EBS com snapshots + S3 versionado com lifecycle | 03 |
| Senha do banco no código, todos com acesso a tudo | IAM com menor privilégio, roles em vez de chaves | 05 |
| Ninguém sabe reconstruir o servidor | 100% Terraform, state remoto, recriação medida (RTO) | 06, 07 |
| "Na minha máquina funciona" | Imagem Docker multi-stage, Compose, Kubernetes | 08, 09 |
| Medo do agente de IA | Docker Sandboxes, MCP com política, auditoria | 10, 11 |
| SQLite corrompido | RDS PostgreSQL gerenciado com backup e PITR | 12, 13 |
| Diretoria sem relatório de vendas | Data lake em S3 + Athena | 13 |
| Ninguém percebe quando cai | CloudWatch: logs, métricas, alarmes, dashboard, custos | 14 |

---

## Plano de aulas

Cada aula tem 4 horas e segue o mesmo ritmo:

| Momento | Duração | O que acontece |
|---|---|---|
| **Antes da aula — TA** | ~1h30 (casa) | Leitura do texto teórico + 5 questões de múltipla escolha |
| Abertura e episódio da narrativa | 15 min | Qual problema da cooperativa vamos atacar hoje |
| Apresentação dos conceitos | 60 min | Slides (`aula-XX.md` / `aula-XX.html`) + demonstração |
| **Laboratório** | 2h15 | Passo a passo prático no Learner Lab ou local |
| Fechamento | 30 min | Revisão, dúvidas, apresentação do TF |
| **Depois da aula — TF** | 1 semana | Trabalho de fixação entregue via Pull Request |

> **Apresentando os slides:** abra o `aula-XX.html` no navegador (Chrome/Edge recomendados). As setas avançam item a item nas listas; o rodapé mostra as seções da aula e `I` (ou o botão ☰ Índice) abre o índice de slides; `F` entra em tela cheia; `P` abre o modo apresentador. Os títulos entram palavra a palavra, os diagramas se desenham ao aparecer e os ícones oficiais dos serviços AWS citados ficam no alto de cada slide ([`docs/img/aws/`](docs/img/aws/)). Para regerar um deck, rode na raiz (para que o `marp.config.mjs` seja usado): `python3 scripts/animar-slides.py aula-XX/aula-XX.md` e `npx @marp-team/marp-cli aula-XX/aula-XX.md -o aula-XX/aula-XX.html --allow-local-files`. Para PDF sem animações: troque `-o ...html` por `--pdf`.

### Módulo 1 — Infraestrutura como Serviço (IaaS)

| Aula | Tema | Episódio da narrativa | Laboratório | Entrega (TF) |
|:---:|---|---|---|---|
| [01](aula-01/) | Kickoff: o problema, modelos de nuvem (IaaS/PaaS/SaaS) e o AWS Learner Lab | *"O servidor embaixo da mesa"* | Criar o portfólio, acessar o Learner Lab, configurar a AWS CLI e rodar o Colheita local | Diagnóstico do cenário atual + matriz de responsabilidade |
| 02 | Virtualização e máquinas virtuais (EC2) | *"Tirando o PC da sala dos fundos"* | Lift-and-shift do Colheita para uma EC2 com user data | Script de user data + análise de tipos de instância e custo |
| 03 | Armazenamento em nuvem: bloco, arquivo e objeto | *"Adeus, pendrive"* | Volume EBS para os dados, snapshot, S3 para fotos e backups com lifecycle | Rotina de backup para S3 + política de retenção |
| 04 | Redes virtuais e segurança (VPC) | *"Cada coisa no seu lugar"* | VPC com subnets públicas/privadas em 2 AZs, rotas, SG e NACL | Diagrama de rede + tabela de regras + testes de conectividade |
| 05 | Gerenciamento de identidade e acesso (IAM) | *"Quem pode mexer no quê?"* | Políticas JSON de menor privilégio, simulador de políticas, instance profile, caça a segredos | Matriz de acesso da cooperativa + políticas documentadas |

### Módulo 2 — Infraestrutura como Código (IaC)

| Aula | Tema | Episódio | Laboratório | Entrega (TF) |
|:---:|---|---|---|---|
| 06 | IaC: conceitos, Terraform e Spec-Driven Development | *"Se sumir, eu recrio"* | Spec em Markdown → Terraform da EC2 + SG + S3; plan/apply/destroy; drift | Spec + código Terraform validado |
| 07 | IaC na prática: módulos, ambientes, state remoto e DR | *"Ensaio de desastre"* | Módulos `network` e `app`, ambientes dev/prod, backend S3, recriação cronometrada | Módulos + relatório de DR com RTO medido |

### Módulo 3 — Contêineres e Orquestração

| Aula | Tema | Episódio | Laboratório | Entrega (TF) |
|:---:|---|---|---|---|
| 08 | Contêineres com Docker | *"Na minha máquina funciona"* | Imagem multi-stage, Compose com PostgreSQL, push para o ECR, execução na EC2 | Dockerfile + compose + imagem no ECR |
| 09 | Kubernetes e orquestração | *"A Festa do Morango chegou"* | Deployment, Service, ConfigMap/Secret, StatefulSet, escala e rollback (kind/k3s) | Manifestos + evidências de escala e rollback |

### Módulo 4 — Docker para Agentes de IA: isolamento e governança

| Aula | Tema | Episódio | Laboratório | Entrega (TF) |
|:---:|---|---|---|---|
| 10 | Agentes de IA com segurança: Docker Sandboxes e MCP | *"O robô não pode apagar nada"* | Agente em microVM (`sbx`), políticas de rede e montagem, MCP Gateway, logs de política | Relatório de políticas + logs de bloqueio |
| 11 | Governança, cadeia de suprimentos e stack do agente com Compose | *"Eu quero saber tudo o que ele fez"* | Assistente Colheita com Model Runner + MCP + política + auditoria; Scout/SBOM; deploy em EC2 | Stack do agente + política Cedar + auditoria |

### Módulo 5 — Plataforma como Serviço (PaaS)

| Aula | Tema | Episódio | Laboratório | Entrega (TF) |
|:---:|---|---|---|---|
| 12 | PaaS com Elastic Beanstalk e serviços gerenciados (RDS) | *"Chega de cuidar de servidor"* | Beanstalk + RDS PostgreSQL, variáveis de ambiente, Auto Scaling, deploy imutável | Ambiente PaaS + teste de carga + comparativo IaaS × PaaS |

### Módulo 6 — Serviços em Nuvem

| Aula | Tema | Episódio | Laboratório | Entrega (TF) |
|:---:|---|---|---|---|
| 13 | Objetos, bancos gerenciados, análise de dados e IA na nuvem | *"Quanto vendemos na festa?"* | Exportação para data lake S3, Glue + Athena, snapshot/restore do RDS | Consultas Athena + relatório de vendas + teste de restore |

### Módulo 7 — Gerenciamento e Monitoramento

| Aula | Tema | Episódio | Laboratório | Entrega (TF) |
|:---:|---|---|---|---|
| 14 | Monitoramento, custos, automação e segurança | *"Ninguém percebeu que caiu"* | CloudWatch (logs, métricas, alarmes, dashboard) via Terraform, SNS, tags e custos, auditoria do agente | Observabilidade como código + relatório de custos |

### Módulo 8 — Projeto Final

| Aula | Tema | Episódio | Laboratório | Entrega (TF) |
|:---:|---|---|---|---|
| 15 | Go-live no AWS Learner Lab e prova teórica | *"Dia da Festa"* | Em casa: recriar tudo do zero, game day (falhas simuladas) e gravação. Na aula: prova teórica | **Prova prática:** go-live + relatório final + gravação |

> As aulas são publicadas neste repositório ao longo do semestre. O link da aula aparece na tabela quando o material estiver disponível.

---

## Estrutura deste repositório

```
implementServ2027_1/
├── README.md                     # Este arquivo: narrativa e plano de aulas
├── app-colheita/                 # O sistema da cooperativa (Python/Flask)
├── docs/
│   ├── learner-lab.md            # Guia do AWS Learner Lab (limites, credenciais, custos)
│   ├── portfolio.md              # Estrutura obrigatória do repositório do aluno
│   ├── avaliacao.md              # Critérios e pesos de avaliação
│   └── img/                      # Imagens gerais
├── aula-01/ … aula-15/           # Uma pasta por aula
│   ├── README.md                 # Roteiro da aula (objetivos, agenda, links)
│   ├── aula-XX.md                # Apresentação (Marp) — fonte
│   ├── aula-XX.html              # Apresentação pronta para projetar
│   ├── TA.md                     # Trabalho Anterior à aula: teoria + 5 questões + referências
│   ├── laboratorio.md            # Passo a passo prático
│   ├── TF.md                     # Trabalho de Fixação: enunciado e regras de entrega
│   ├── relatorio-TF.md           # Descrição do TF para a coordenação (objetivo e entrega esperada)
│   └── img/                      # Diagramas da aula
├── entregas/                     # ÚNICA pasta que recebe PRs dos alunos
│   ├── README.md                 # Como entregar
│   └── aula-01/ … aula-15/
└── .github/
    ├── pull_request_template.md
    ├── CODEOWNERS
    └── workflows/validar-entrega.yml   # Bloqueia PR que altera arquivos fora de entregas/
```

---

## Como funciona a entrega

Os alunos trabalham em **dois repositórios**:

| Repositório | Dono | Para que serve |
|---|---|---|
| **`unifaat_infra_portifolio`** | Aluno (público, no GitHub do aluno) | Todo o código e documentação produzidos no semestre, uma pasta por aula (`aula-01/`, `aula-02/`, …) |
| **Este repositório** (fork) | Professor | Apenas o arquivo `entregas/aula-XX/SEU-RA/entrega.md`, enviado por Pull Request, com o link para o portfólio e as evidências |

Resumo do fluxo de cada TF:

1. Desenvolva no `unifaat_infra_portifolio`, na pasta `aula-XX/`, numa branch `feature/aula-XX-...` e faça merge na `main`.
2. No seu fork deste repositório, crie a branch `entregas/aula-XX/SEU-RA`.
3. Adicione **somente** `entregas/aula-XX/SEU-RA/entrega.md`.
4. Abra o PR com o título `[Aula XX] RA: SEU-RA`, sem o seu nome.

O passo a passo completo está em [entregas/README.md](entregas/README.md) e no `TF.md` de cada aula. A estrutura obrigatória do portfólio está em [docs/portfolio.md](docs/portfolio.md).

> PRs que alterem qualquer arquivo fora de `entregas/` são bloqueados automaticamente.

---

## Ambiente: AWS Academy Learner Lab

Toda a parte de nuvem do curso roda no **AWS Learner Lab**, uma conta AWS educacional com crédito limitado. Leia [docs/learner-lab.md](docs/learner-lab.md) antes da Aula 01. Os pontos que mais derrubam alunos:

- A **sessão dura 4 horas**. Ao expirar, instâncias EC2 são **paradas** (não apagadas) e as credenciais mudam. Atualize `~/.aws/credentials` a cada sessão.
- Use a região **`us-east-1`**.
- Você **não pode criar usuários nem roles do IAM**. Use a role **`LabRole`** e o instance profile **`LabInstanceProfile`**.
- O **crédito é único para o semestre inteiro**. Recurso esquecido ligado consome o orçamento do seu projeto final. **Destrua tudo ao fim de cada laboratório** (`terraform destroy`).
- EC2 até `large` e no máximo **9 instâncias** ligadas; RDS até `medium`, disco **gp2**, **sem Multi-AZ**.
- EKS/ECS, Bedrock, Budgets/Cost Explorer e Fault Injection Service **não** estão liberados: o curso usa kind/k3s, modelo local, tags + Pricing Calculator e caos manual. O Athena só existe na variante *Associate* do Learner Lab; a Aula 13 tem um plano B com DuckDB.

## Stack do curso

| Ferramenta | Uso |
|---|---|
| AWS (EC2, EBS, S3, VPC, IAM, RDS, Elastic Beanstalk, ECR, Athena, Glue, CloudWatch, SNS) | Plataforma de nuvem (Learner Lab) |
| Terraform ≥ 1.10 | Infraestrutura como Código |
| Docker Engine/Desktop, Docker Compose, Docker Model Runner, Docker Scout | Contêineres e stack do agente |
| Docker Sandboxes (`sbx`) e MCP | Execução isolada e governada de agentes de IA |
| Kubernetes (kind localmente, k3s em EC2) | Orquestração |
| Kiro | Spec-Driven Development e geração assistida de IaC |
| Git + GitHub | Portfólio e entregas via Pull Request |
| Python 3.12 + Flask | Aplicação Colheita e agente |

## Metodologia: Spec-Driven Development e IA com responsabilidade

```
Spec (Markdown) → Kiro/LLM gera IaC → terraform validate → terraform plan → revisão humana → apply → evidência → destroy
```

- Toda infraestrutura começa com uma **spec** em Markdown no portfólio (o que, por quê, custo, segurança).
- Código gerado por IA é **rascunho**: só é aplicado depois de `terraform validate`, `terraform plan` e revisão humana com checklist de segurança e custos.
- Agentes que alteram arquivos ou executam comandos rodam **dentro de Docker Sandboxes**, nunca direto na máquina do aluno nem na conta AWS.

> **Princípio da disciplina:** infraestrutura tem consequências reais: custo, exposição de segurança e perda de dados. Nunca se aplica código Terraform sem `plan` e revisão humana, e nunca se dá a um agente mais acesso do que a tarefa exige.

## Avaliação

Resumo (detalhes em [docs/avaliacao.md](docs/avaliacao.md)):

| Componente | Pontos na nota final |
|---|:---:|
| Prova (Aula 15): prática, 5,0 + teórica, 5,0 = 0 a 10, com peso 8 | 8,0 |
| TFs das aulas 01 a 14 (via PR) | 1,5 |
| TAs (questões antes da aula, 15×) | 0,5 |

## Pré-requisitos dos alunos

- Conta no GitHub e Git instalado
- Acesso ao curso **AWS Academy Learner Lab** (convite enviado pelo professor)
- AWS CLI v2, Terraform ≥ 1.10, Docker (Desktop ou Engine com Compose v2)
- Editor: Kiro ou VS Code
- A partir da Aula 10: Docker Sandboxes (`sbx`). Requer Windows 11 (com o Windows Hypervisor Platform ligado), macOS 14+ com Apple Silicon ou Ubuntu 24.04+ com KVM. Quem não tiver um desses usa os computadores do laboratório da faculdade, os Cloud Sandboxes (`sbx --cloud`) ou faz o laboratório em dupla. Uma EC2 comum **não** serve, porque não oferece virtualização aninhada (KVM).

## Dúvidas

Abra uma *issue* neste repositório ou use o canal da disciplina.
