# Trabalho de Fixação (TF) — Aula 01: Diagnóstico do cenário atual

## Desafio

Você é o novo Squad de Infraestrutura da Cooperativa Colheita Viva. Antes de migrar qualquer coisa, a diretoria quer um **diagnóstico** claro: o que existe hoje, quais os riscos, o que a nova solução precisa garantir e para qual modelo de serviço (IaaS, PaaS ou SaaS) cada componente deve ir. Prove também que seu ambiente de trabalho (portfólio + AWS CLI no Learner Lab) está pronto.

---

## Informações de Entrega

| Item | Detalhe |
|------|---------|
| **Prazo** | 1 semana após a aula (até 23h59 do dia anterior à aula seguinte) |
| **Forma de entrega** | Pull Request (PR) para o repositório da disciplina |
| **Pasta de entrega no fork** | `entregas/aula-01/SEU-RA/` |
| **Conteúdo do PR** | Apenas o arquivo `entrega.md` com link do repositório + evidências |
| **Arquivos do projeto** | No repositório `unifaat_infra_portifolio`, pasta `aula-01/` e `docs/diagnostico.md` |

### Como Entregar via Pull Request

1. Faça um **fork** do repositório da disciplina (se ainda não fez)
2. Clone o seu fork localmente
3. Crie a branch `entregas/aula-01/SEU-RA` e a pasta `entregas/aula-01/SEU-RA/`
4. Adicione **apenas** o arquivo `entrega.md` (modelo abaixo); os arquivos do projeto ficam no `unifaat_infra_portifolio`
5. Faça commit e push para o seu fork
6. Abra um **Pull Request** para o repositório original

**Modelo do arquivo `entrega.md`:**

```markdown
# Entrega — Aula 01: Diagnóstico do cenário atual

**RA:** [Seu RA, só números]
**Data:** [Data da entrega]

## Repositório

- URL: https://github.com/SEU-USUARIO/unifaat_infra_portifolio
- Diagnóstico: https://github.com/SEU-USUARIO/unifaat_infra_portifolio/blob/main/docs/diagnostico.md
- Pasta da aula: https://github.com/SEU-USUARIO/unifaat_infra_portifolio/tree/main/aula-01

## Checklist

- [ ] Portfólio público com README, .gitignore e estrutura de pastas
- [ ] `docs/diagnostico.md` com as 5 seções preenchidas
- [ ] Pelo menos 6 riscos classificados (probabilidade × impacto)
- [ ] Matriz de responsabilidade com todos os componentes
- [ ] Evidência da AWS CLI configurada no Learner Lab
- [ ] Evidência do Colheita rodando localmente e do teste de carga

## Evidência da AWS CLI

[Cole a saída de `aws sts get-caller-identity --query Account --output text` (só o número da conta: a saída completa mostra o seu nome) e de `aws ec2 describe-availability-zones --query "AvailabilityZones[].ZoneName" --output text`]

## Evidência do Colheita local

[Cole a saída do `docker ps --filter name=colheita`, do `curl http://localhost:8000/health` e o resumo do `festa-do-morango.sh`]

## Uso de IA

[Onde usou, qual ferramenta, o que revisou]

## Reflexão

[3 a 5 linhas: qual risco do cenário atual você considera mais grave e por quê]
```

---

## Exercício

### Parte A — Portfólio (estrutura)

- [ ] Repositório **público** chamado exatamente `unifaat_infra_portifolio`
- [ ] `README.md` com autoria (sem o RA), descrição do projeto e tabela de status das aulas
- [ ] `.gitignore` com regras para Terraform, chaves, credenciais e Python
- [ ] Pastas `docs/`, `docs/img/` e `aula-01/`
- [ ] `aula-01/README.md` explicando o que foi feito na aula e como reproduzir

### Parte B — Diagnóstico (`docs/diagnostico.md`)

1. **Componentes atuais:** tabela com aplicação, banco, fotos, backup, rede e acesso, indicando onde estão e o problema de cada um.
2. **Riscos:** no mínimo **6 riscos**, cada um com probabilidade (Baixa/Média/Alta), impacto (Baixo/Médio/Alto) e o incidente ou evidência que o sustenta. Inclua pelo menos um risco de **segurança** e um de **custo/pessoas**.
3. **Teste de carga local:** saída do `festa-do-morango.sh` com sua análise (o PC aguentaria a festa real? por quê?).
4. **Requisitos da nova solução:** disponibilidade, recuperação (tempo máximo fora do ar e quantidade máxima de dados que pode ser perdida — esses serão o RTO e o RPO da Aula 07), segurança, custo e requisitos do Assistente de IA.
5. **Matriz de responsabilidade:** para cada componente, o modelo proposto (IaaS/PaaS/SaaS), um serviço AWS candidato e o que deixa de ser responsabilidade da cooperativa.

### Parte C — Ambiente

- [ ] `aula-01/conta.txt` com a saída de `aws sts get-caller-identity --query Account --output text`
- [ ] `aula-01/azs.txt` com as AZs de `us-east-1`

---

### Evidências Obrigatórias

#### 1. AWS CLI configurada
```bash
aws sts get-caller-identity --query Account --output text
# deve mostrar o número da conta (12 dígitos). Não publique a saída completa: ela traz o seu nome
```

#### 2. Colheita rodando em contêiner
```bash
docker ps --filter name=colheita
curl -s http://localhost:8000/health
./festa-do-morango.sh http://localhost:8000 2000 100
```

---

> **⚠️ NÃO inclua no PR nem no portfólio:**
> - O arquivo `~/.aws/credentials` ou qualquer `aws_secret_access_key` / `aws_session_token`
> - O arquivo `colheita.db`
> - A pasta `.venv/`

---

### Critérios de Avaliação

| Critério | Peso | Descrição |
|----------|------|-----------|
| Estrutura do portfólio | 15% | Público, README, .gitignore, pastas, aula-01/README.md |
| Componentes e riscos | 30% | 6+ riscos bem justificados, com probabilidade e impacto coerentes |
| Requisitos | 20% | Requisitos mensuráveis (ex.: "voltar em até 1 h", "perder no máximo 15 min de pedidos") |
| Matriz de responsabilidade | 20% | Escolhas de IaaS/PaaS/SaaS coerentes e justificadas |
| Evidências | 15% | AWS CLI e Colheita local comprovados, sem segredos expostos |

A nota do TF vai de 0 a 10, pela soma dos critérios. Regras em [docs/avaliacao.md](../docs/avaliacao.md).

---

### Desafios Extras (opcionais, não valem ponto)

1. **Estimativa de custo:** use a [AWS Pricing Calculator](https://calculator.aws/) para estimar o custo mensal de 1 EC2 `t3.small` + 30 GB de EBS + 10 GB de S3 em `us-east-1` e compare com o preço de um PC novo (CAPEX × OPEX).
2. **Diagrama:** desenhe o cenário atual (draw.io, Excalidraw ou Mermaid) e salve em `docs/img/`.
3. **Latência:** compare a latência de Atibaia até `us-east-1` e `sa-east-1` (sites como cloudping) e comente a escolha de região.

---

### Lembretes Importantes

> **⚠️ Credenciais:** as credenciais do Learner Lab mudam a cada sessão. Se o `sts get-caller-identity` falhar, copie-as de novo de **AWS Details**.

> **📋 Fluxo de trabalho recomendado:**
> 1. Termine o diagnóstico na branch `feature/aula-01-diagnostico`
> 2. Faça merge na `main` do portfólio e push
> 3. Confira os links em uma aba anônima
> 4. Crie o `entrega.md` no fork da disciplina e abra o PR

---

### Prazo e Formato de Entrega

- **Prazo:** 1 semana após a aula (até 23h59 do dia anterior à aula seguinte)
- **Formato:** Pull Request no repositório da disciplina
- **Branch:** `entregas/aula-01/SEU-RA`
- **Target:** branch `main`
- **Destino do arquivo:** `entregas/aula-01/SEU-RA/entrega.md`
- **Título do PR:** `[Aula 01] RA: SEU-RA` (sem o seu nome)

---

## Entrega

### 1 — Publicar no portfólio

```bash
cd unifaat_infra_portifolio
git checkout feature/aula-01-diagnostico
git add docs/ aula-01/ README.md .gitignore
git commit -m "feat(aula-01): diagnóstico do cenário atual"
git checkout main
git merge feature/aula-01-diagnostico
git push origin main
git push origin feature/aula-01-diagnostico
```

### 2 — Registrar entrega no fork da disciplina

```bash
cd /caminho/para/implementServ2027_1
git checkout main && git pull upstream main
git checkout -b entregas/aula-01/SEU-RA
mkdir -p entregas/aula-01/SEU-RA
# Crie o arquivo entrega.md (modelo na seção Informações de Entrega)
git add entregas/aula-01/SEU-RA/entrega.md
git commit -m "feat(aula-01): entrega TF - RA SEU-RA"
git push -u origin entregas/aula-01/SEU-RA
```

Abra o Pull Request no GitHub com:
- **Título:** `[Aula 01] RA: SEU-RA` (sem o seu nome)
- **Base:** `main` (AleTavares/implementServ2027_1)
- **Compare:** `entregas/aula-01/SEU-RA` (seu fork)

> **Dúvidas?** Abra uma issue no repositório ou pergunte no canal da disciplina.
