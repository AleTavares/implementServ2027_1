# Laboratório — Aula 01: Portfólio, Learner Lab, AWS CLI e o Colheita

> **Duração:** ~1h30 (+20 a 40 min se o Docker ainda não estiver instalado: faça a Parte 0 antes da aula, se puder) · **Ambiente:** seu computador + AWS Learner Lab
> **Resultado:** portfólio criado, Docker e AWS CLI funcionando, Colheita rodando em contêiner, diagnóstico iniciado.

---

## Parte 0 — Ferramentas (faça antes, se puder)

| Ferramenta | Verificação | Instalação |
|---|---|---|
| Git | `git --version` | <https://git-scm.com/downloads> |
| AWS CLI v2 | `aws --version` (deve mostrar `aws-cli/2.x`) | <https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html> |
| **Docker** | `docker --version` e `docker compose version` | Passo a passo na **Parte 0.1** |
| curl e jq | `curl --version` e `jq --version` | Ubuntu: `apt`; macOS: `brew install jq`; Windows: já vêm no Git Bash (jq: `winget install jqlang.jq`) |
| Editor | Kiro ou VS Code | <https://kiro.dev> / <https://code.visualstudio.com> |

> Você **não** precisa instalar Python: o Colheita roda dentro de um **contêiner Docker**, que já traz o Python e as bibliotecas certas. É a primeira lição do semestre: o ambiente vai junto com a aplicação.

Linux (Ubuntu), Git + AWS CLI:

```bash
sudo apt update && sudo apt install -y git curl unzip jq
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o awscliv2.zip
unzip -q awscliv2.zip && sudo ./aws/install && aws --version
```

Windows: use o instalador MSI da AWS CLI e o Git for Windows. Rode os comandos deste roteiro no **Git Bash**.

### Parte 0.1 — Instalar o Docker

O Docker roda o Colheita em um **contêiner**: um pacote com a aplicação e tudo de que ela precisa, que funciona igual no seu computador, no do colega e, mais adiante, na AWS. Vamos usá-lo de novo nas Aulas 08 a 15.

#### Windows 10/11 (Docker Desktop)

Requisitos: Windows 10 22H2 ou Windows 11 23H2 (ou mais novo), 64 bits, **8 GB de RAM** e **virtualização ligada** na BIOS/UEFI (no Gerenciador de Tarefas → Desempenho → CPU, "Virtualização: Habilitado").

1. Abra o **PowerShell como administrador** e instale/atualize o WSL 2 (o Linux que o Docker usa por baixo):

   ```powershell
   wsl --install
   wsl --update
   wsl --version          # "Versão do WSL" deve ser 2.1.5 ou maior
   ```

   Reinicie o computador se ele pedir.
2. Baixe o **Docker Desktop for Windows** em <https://docs.docker.com/desktop/setup/install/windows-install/> (ou pela Microsoft Store) e execute o instalador.
3. Na tela de configuração, deixe marcado **Use WSL 2 instead of Hyper-V**. A instalação "per-user" não pede administrador.
4. Abra o **Docker Desktop** pelo menu Iniciar, aceite os termos e espere o indicador no canto inferior esquerdo ficar **verde** ("Engine running"). Não precisa criar conta.
5. Feche e abra o **Git Bash** e siga para a verificação.

#### macOS (Docker Desktop)

1. Baixe o **Docker.dmg** certo para o seu Mac em <https://docs.docker.com/desktop/setup/install/mac-install/>: **Apple silicon** (M1, M2, M3, M4…) ou **Intel** (menu  → Sobre este Mac → "Chip" ou "Processador").
2. Abra o `.dmg` e arraste o **Docker** para **Aplicativos**.
3. Abra o **Docker** em Aplicativos, aceite os termos e espere o ícone da baleia na barra de menus parar de animar. Não precisa criar conta.

Com Homebrew, os passos 1 e 2 viram `brew install --cask docker`.

#### Linux (Ubuntu 22.04, 24.04 ou 26.04): Docker Engine

Use o repositório oficial do Docker (o pacote `docker.io` do Ubuntu costuma estar desatualizado e não traz o `docker compose`):

```bash
# 1. Remover versões antigas/conflitantes (pode dar "não instalado": tudo bem)
sudo apt remove -y docker.io docker-compose docker-compose-v2 docker-doc podman-docker containerd runc 2>/dev/null

# 2. Chave e repositório oficial
sudo apt update && sudo apt install -y ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF

# 3. Instalar o Docker Engine, o buildx e o compose
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

# 4. Usar o docker sem sudo
sudo usermod -aG docker $USER
newgrp docker              # ou saia da sessão e entre de novo
```

> O grupo `docker` equivale a acesso de administrador na máquina: faça isso só no seu computador.

#### Verificação (todos os sistemas)

```bash
docker --version                 # Docker version 29.x ...
docker compose version           # Docker Compose version v2.x ou mais novo (hoje sai v5.x)
docker run --rm hello-world      # deve imprimir "Hello from Docker!"
```

Se o `hello-world` funcionou, o Docker está pronto. Se não, veja **Problemas comuns** no fim deste roteiro.

---

## Parte 1 — Criar o portfólio `unifaat_infra_portifolio`

1. No GitHub: **New repository** → nome **`unifaat_infra_portifolio`** → **Public** → marque **Add a README file** → **Create repository**.
2. Clone e crie a estrutura:

```bash
git clone https://github.com/SEU-USUARIO/unifaat_infra_portifolio.git
cd unifaat_infra_portifolio
mkdir -p docs/img aula-01
```

3. Crie o `.gitignore` (copie o modelo de [docs/portfolio.md](../docs/portfolio.md)):

```bash
cat > .gitignore <<'EOF'
.terraform/
*.tfstate
*.tfstate.*
*.tfvars
!example.tfvars
.terraform.tfstate.lock.info
crash.log
tfplan
*.pem
*.ppk
.env
credentials
*.key
__pycache__/
.venv/
*.db
.DS_Store
Thumbs.db
EOF
```

4. Substitua o `README.md`:

```markdown
# unifaat_infra_portifolio

Portfólio da disciplina **Implementação de Servidores em Nuvem** — UniFAAT 2027-1

**Autoria:** seu usuário do GitHub (o nome é opcional; **não ponha o RA**, porque o repositório é público)

Projeto: migração do sistema Colheita (Cooperativa Colheita Viva) para a AWS.

| Aula | Tema | Status |
|:-:|---|:-:|
| 01 | Diagnóstico e ambiente | 🟡 em andamento |
| 02 | EC2 | ⬜ |
```

5. Primeiro commit:

```bash
git add .
git commit -m "chore: estrutura inicial do portfólio"
git push origin main
```

✅ **Checkpoint 1:** o repositório abre em uma aba anônima do navegador (é público).

---

## Parte 2 — Fork do repositório da disciplina

1. Abra <https://github.com/AleTavares/implementServ2027_1> e clique em **Fork**.
2. Clone o fork **fora** da pasta do portfólio:

```bash
cd ..
git clone https://github.com/SEU-USUARIO/implementServ2027_1.git
cd implementServ2027_1
git remote add upstream https://github.com/AleTavares/implementServ2027_1.git
git remote -v
```

> A cada aula nova, rode `git checkout main && git pull upstream main` para receber o material.

---

## Parte 3 — Acessar o AWS Learner Lab

1. Entre em <https://awsacademy.instructure.com> → curso **Learner Lab** → **Modules** → **Launch AWS Academy Learner Lab**.
2. Clique em **Start Lab** e aguarde a bolinha ao lado de **AWS** ficar **verde**.
3. Observe no painel: **tempo restante da sessão** e **crédito usado** (`Used $0 of $XX`). Anote o valor total do seu crédito.
4. Clique em **AWS** para abrir o console. No canto superior direito, confirme a região **N. Virginia (us-east-1)**.
5. No console, abra **EC2** e veja a lista de **Availability Zones** em **EC2 Dashboard → Service health / Zones**.

---

## Parte 4 — Configurar a AWS CLI com as credenciais do Learner Lab

1. No painel do Learner Lab: **AWS Details** → ao lado de *AWS CLI*, clique em **Show**.
2. Copie o bloco inteiro e grave no arquivo de credenciais:

```bash
mkdir -p ~/.aws
nano ~/.aws/credentials     # cole o bloco [default] com as 3 linhas
```

3. Configure a região:

```bash
cat > ~/.aws/config <<'EOF'
[default]
region = us-east-1
output = json
EOF
```

4. Teste:

```bash
aws sts get-caller-identity
```

Saída esperada (valores mudam):

```json
{
    "UserId": "AROA...:user1234567=Seu_Nome",
    "Account": "123456789012",
    "Arn": "arn:aws:sts::123456789012:assumed-role/voclabs/user1234567=Seu_Nome"
}
```

5. Explore a infraestrutura global pela CLI:

```bash
# Quantas regiões a conta enxerga?
aws ec2 describe-regions --query "Regions[].RegionName" --output table

# Quais AZs existem em us-east-1?
aws ec2 describe-availability-zones --query "AvailabilityZones[].[ZoneName,ZoneId,State]" --output table

# Quais tipos de instância "t3" existem na região?
aws ec2 describe-instance-types --filters "Name=instance-type,Values=t3.*" \
  --query "InstanceTypes[].[InstanceType,VCpuInfo.DefaultVCpus,MemoryInfo.SizeInMiB]" --output table
```

Salve as saídas para o diagnóstico:

```bash
cd ../unifaat_infra_portifolio
aws sts get-caller-identity --query Account --output text > aula-01/conta.txt
aws ec2 describe-availability-zones --query "AvailabilityZones[].ZoneName" --output text > aula-01/azs.txt
```

> ⚠️ **Nunca** faça commit de `~/.aws/credentials`. A saída completa do `get-caller-identity` traz o seu **nome** no ARN: não a publique. O `conta.txt` tem só o número da conta e pode ir para o portfólio.

✅ **Checkpoint 2:** `aws sts get-caller-identity` retorna um ARN com `assumed-role/voclabs`.

**Se der `ExpiredToken`:** a sessão foi renovada; copie de novo o bloco de **AWS Details**.

---

## Parte 5 — Conhecer o Colheita (rodando "embaixo da mesa")

Vamos rodar o sistema como ele roda hoje na cooperativa: **uma única máquina**, com o banco SQLite no próprio disco. A diferença é que, em vez de instalar Python e bibliotecas no seu computador, você roda o Colheita em um **contêiner Docker**.

### 5.1 Construir a imagem e subir o contêiner

```bash
cd ../implementServ2027_1/app-colheita
docker build -t colheita:1.0.0 .
```

O `docker build` lê o `Dockerfile` da pasta e monta uma **imagem**: o Python, as bibliotecas do `requirements.txt` e o `app.py`, tudo empacotado. A primeira vez leva 1 a 2 minutos (baixa a imagem base do Python).

```bash
docker images colheita                                   # a imagem que você acabou de criar
docker run -d --name colheita -p 8000:8000 colheita:1.0.0
docker ps                                                # STATUS "Up ... (healthy)" depois de ~30 s
```

| Opção | O que faz |
|---|---|
| `-d` | Roda em segundo plano e devolve o terminal |
| `--name colheita` | Dá um nome ao contêiner, para usar nos próximos comandos |
| `-p 8000:8000` | Liga a porta 8000 do seu computador à porta 8000 do contêiner |

Abra <http://localhost:8000> no navegador e teste a API:

```bash
curl -s http://localhost:8000/health
curl -s http://localhost:8000/api/produtos | jq '.[] | {id, nome, estoque}'

# Fazer um pedido
curl -s -X POST http://localhost:8000/api/pedidos \
  -H 'Content-Type: application/json' \
  -d '{"cliente":"Ana","produto_id":1,"quantidade":3}'

# Os logs do Colheita (cada requisição vira uma linha)
docker logs --tail 5 colheita
```

### 5.2 Simular a Festa do Morango

Ainda na pasta `app-colheita`:

```bash
./festa-do-morango.sh http://localhost:8000 2000 100
```

Observe:

- Quantas requisições responderam `201` (pedido criado) e quantas `409` (recusado)? Compare com o estoque de morango que apareceu em `/api/produtos`.
- Quanto tempo levou?
- Onde está o banco? Veja o arquivo **dentro** do contêiner: `docker exec colheita ls -lh /app/colheita.db`. O que aconteceria se esta máquina desligasse agora?

### 5.3 Simular a queda de energia

Primeiro, um desligamento "comportado": a máquina desliga e liga de novo.

```bash
docker stop colheita && docker start colheita
until curl -sf http://localhost:8000/health >/dev/null; do sleep 1; done   # espera o Colheita subir
curl -s http://localhost:8000/api/pedidos | jq '.[0].id // 0'   # número do último pedido: continuam lá
```

> A API lista só os **200 pedidos mais recentes**, então `jq length` pararia em 200. Como os ids são sequenciais e nada foi apagado, o id do pedido mais recente diz quantos pedidos existem.

Agora o pior caso: o disco do PC queimou. Apague o contêiner (e, com ele, o arquivo do banco) e suba outro:

```bash
docker rm -f colheita
docker run -d --name colheita -p 8000:8000 colheita:1.0.0
until curl -sf http://localhost:8000/health >/dev/null; do sleep 1; done
curl -s http://localhost:8000/api/pedidos | jq '.[0].id // 0'   # e agora?
```

**Pergunta para o diagnóstico:** quantos pedidos a cooperativa perdeu? Como ela recuperaria isso hoje? (Na Aula 08 você vai guardar os dados **fora** do contêiner, em um volume; na Aula 12, em um banco gerenciado na AWS.)

✅ **Checkpoint 3:** o Colheita rodou em contêiner, você fez pedidos, rodou a simulação e "perdeu" o banco.

---

## Parte 6 — Diagnóstico do cenário atual

No portfólio, crie `docs/diagnostico.md` com o modelo abaixo e comece a preencher em aula (termine no TF):

```markdown
# Diagnóstico do cenário atual — Colheita

## 1. Componentes atuais
| Componente | Onde está hoje | Problema |
|---|---|---|
| Aplicação Colheita | PC de 2016, sala dos fundos | ... |
| Banco de dados | SQLite no disco do PC | ... |
| Fotos | pasta local | ... |
| Backup | pendrive semanal | ... |
| Rede | roteador residencial, IP dinâmico | ... |
| Acesso | senha compartilhada | ... |

## 2. Riscos (probabilidade × impacto)
| Risco | Probabilidade (B/M/A) | Impacto (B/M/A) | Evidência/incidente |
|---|---|---|---|

## 3. Teste de carga local
(cole a saída do festa-do-morango.sh e comente)

## 4. Requisitos para a nova solução
- Disponibilidade: ...
- Recuperação (quanto tempo fora e quantos dados podemos perder): ...
- Segurança: ...
- Custo: ...
- Assistente de IA: ...

## 5. Matriz de responsabilidade (para onde cada componente vai)
| Componente | Modelo proposto (IaaS/PaaS/SaaS) | Serviço AWS candidato | Quem passa a cuidar do quê |
|---|---|---|---|
```

---

## Parte 7 — Publicar

```bash
cd ../unifaat_infra_portifolio
git checkout -b feature/aula-01-diagnostico
git add .
git commit -m "feat(aula-01): diagnóstico inicial e ambiente AWS CLI"
git push -u origin feature/aula-01-diagnostico
```

Termine o diagnóstico no TF e faça o merge na `main`.

---

## Limpeza

Hoje nada foi criado na AWS. Mesmo assim, crie o hábito:

1. No Learner Lab, clique em **End Lab**.
2. Remova o contêiner do Colheita: `docker rm -f colheita` (a imagem `colheita:1.0.0` pode ficar; ela será útil na Aula 08).
3. Feche o Docker Desktop se não for usar (Windows/macOS): ele consome memória mesmo parado.

## Problemas comuns

| Sintoma | Solução |
|---|---|
| `aws: command not found` | Reinstale a AWS CLI v2 e abra um novo terminal |
| `Unable to locate credentials` | O arquivo `~/.aws/credentials` não existe ou o perfil não se chama `[default]` |
| `ExpiredToken` | Sessão nova do Learner Lab: copie as credenciais de novo |
| `docker: command not found` | Docker Desktop não está aberto (Windows/macOS) ou o terminal foi aberto antes da instalação: abra um novo terminal |
| `Cannot connect to the Docker daemon` / `error during connect` | O Docker não está rodando: abra o Docker Desktop e espere ficar verde; no Linux, `sudo systemctl start docker` |
| `permission denied ... /var/run/docker.sock` (Linux) | Faltou o grupo `docker`: `sudo usermod -aG docker $USER` e saia/entre da sessão (ou `newgrp docker`) |
| Docker Desktop: "WSL 2 is not installed" / "Virtualization not enabled" | Rode `wsl --install` e `wsl --update` no PowerShell (admin); ative a virtualização (Intel VT-x / AMD-V) na BIOS/UEFI |
| `port is already allocated` na porta 8000 | Algo já usa a porta (talvez outro contêiner: `docker ps`). Use outra: `-p 8001:8000` e acesse `localhost:8001` |
| `Conflict. The container name "/colheita" is already in use` | Já existe um contêiner com esse nome: `docker rm -f colheita` e rode de novo |
| `./festa-do-morango.sh: Permission denied` | `chmod +x festa-do-morango.sh` (ou `bash festa-do-morango.sh ...`) |
