# Guia do AWS Academy Learner Lab

Todo o trabalho em nuvem da disciplina acontece no **AWS Academy Learner Lab**. Ele é uma conta AWS real, com algumas restrições e um crédito fixo para o semestre. Leia este guia antes da Aula 01 e volte a ele sempre que algo "estranho" acontecer.

## 1. Acessar o laboratório

1. Aceite o convite do **AWS Academy** que chegou no seu e-mail institucional e crie sua senha.
2. Entre em <https://awsacademy.instructure.com>, abra o curso **Learner Lab** da turma.
3. Vá em **Modules → Launch AWS Academy Learner Lab**.
4. Clique em **Start Lab**. Aguarde o indicador ao lado de "AWS" ficar **verde** (1 a 3 minutos).
5. Clique em **AWS** (indicador verde) para abrir o console. Confira no canto superior direito a região **N. Virginia (`us-east-1`)**.

## 2. Regras que você precisa conhecer

| Regra | Consequência prática |
|---|---|
| A sessão dura **4 horas** (o cronômetro aparece no painel) | Ao expirar, as instâncias EC2 são **paradas** e as credenciais mudam. Clique em **Start Lab** de novo para renovar. Instâncias paradas voltam ao rodar `start`. |
| Recursos **persistem** entre sessões (S3, RDS, VPC, EBS…) | O que você esquecer ligado continua consumindo crédito. RDS em execução, NAT Gateway e Load Balancer cobram por hora mesmo fora da sessão. |
| **Crédito único** para o semestre (o valor aparece no painel, "Used $X of $Y") | Se o crédito acabar, a conta é **bloqueada e todos os recursos apagados**. Isso inclui o seu projeto final. |
| Regiões suportadas: `us-east-1` (padrão) e `us-west-2` | Use sempre `us-east-1` na disciplina. |
| IAM restrito: **não é possível criar usuários, grupos nem roles** | Use a role existente **`LabRole`** e o instance profile **`LabInstanceProfile`**. Políticas que você escrever ficam como especificação/documentação ou são testadas no simulador. |
| Tipos de instância limitados (família nano a large) e quantidade de instâncias simultâneas limitada | Use `t3.micro` / `t3.small` como padrão. Só use `t3.medium`/`t3.large` quando o laboratório pedir. |
| Par de chaves pronto: **`vockey`** | Baixe a chave privada em **AWS Details → Download PEM** (Linux/macOS) ou **Download PPK** (PuTTY). |

> Consulte o botão **Readme** dentro do Learner Lab: ele traz a lista oficial e atualizada de serviços e limites da sua turma. Se este guia e o Readme divergirem, vale o Readme.

## 3. Credenciais para AWS CLI e Terraform

As credenciais do Learner Lab são **temporárias** (têm `aws_session_token`) e mudam a cada sessão.

1. No painel do Learner Lab, clique em **AWS Details → AWS CLI: Show**.
2. Copie o bloco exibido e cole em `~/.aws/credentials` (Windows: `%UserProfile%\.aws\credentials`), substituindo o perfil `[default]`:

   ```ini
   [default]
   aws_access_key_id=ASIA...
   aws_secret_access_key=...
   aws_session_token=IQoJb3JpZ2luX2VjE...
   ```

3. Configure a região em `~/.aws/config`:

   ```ini
   [default]
   region = us-east-1
   output = json
   ```

4. Teste:

   ```bash
   aws sts get-caller-identity
   ```

   A resposta deve mostrar um ARN com `assumed-role/voclabs/...`.

> **Nunca** faça commit do arquivo `credentials`, nem cole as chaves em código, prints ou PRs. Mesmo temporárias, elas dão acesso à sua conta.

O Terraform lê as mesmas credenciais automaticamente. Não coloque chaves no bloco `provider "aws"`.

## 4. Rotina de economia (faça em TODO laboratório)

1. Antes de começar: confira o crédito usado no painel.
2. Use **tags** em tudo: `Project=colheita`, `Owner=SEU-RA`, `Aula=XX`.
3. Ao terminar: `terraform destroy` (ou apague pelo console o que criou manualmente).
4. Confira no console: **EC2 → Instances**, **EC2 → Volumes**, **EC2 → Elastic IPs**, **VPC → NAT gateways**, **RDS → Databases**, **Elastic Beanstalk → Environments**, **EC2 → Load Balancers**.
5. Clique em **End Lab** ao sair.

| Recurso | Ordem de grandeza do custo (us-east-1) | Cuidado |
|---|---|---|
| EC2 `t3.micro` | ~US$ 0,01/h | Parada não cobra CPU, mas o EBS continua cobrando |
| NAT Gateway | ~US$ 0,045/h + dados | **O mais esquecido.** ~US$ 33/mês parado sem uso |
| Application Load Balancer | ~US$ 0,0225/h + LCU | Beanstalk com balanceador cria um |
| RDS `db.t3.micro` | ~US$ 0,017/h + storage | Pare ou apague após o laboratório |
| Elastic IP não associado | ~US$ 0,005/h | Libere (release) após o uso |
| S3 | centavos por GB/mês | Esvazie buckets de laboratório |

Valores aproximados para planejamento; consulte a [AWS Pricing Calculator](https://calculator.aws/).

## 5. Problemas comuns

| Sintoma | Causa provável | Solução |
|---|---|---|
| `ExpiredToken` / `InvalidClientTokenId` | Sessão nova, credencial antiga | Copie de novo o bloco de **AWS Details** |
| `UnauthorizedOperation` ao criar role/usuário | Restrição do Learner Lab | Use `LabRole` / `LabInstanceProfile` |
| `You are not authorized to perform iam:PassRole` | Tentou passar uma role diferente de `LabRole` | Use exatamente `LabRole` / `LabInstanceProfile` |
| Instância sumiu do IP de antes | Sessão expirou e a instância foi parada; ao religar, o IP público mudou | Use o novo IP, ou um Elastic IP |
| Serviço não aparece / acesso negado | Serviço não liberado no Learner Lab | Confira o Readme do lab; avise o professor |

## 6. Serviços do curso × restrições do Learner Lab

Tudo o que os laboratórios e TFs pedem foi conferido contra a lista oficial de serviços do Learner Lab. Esta página registra **o que o ambiente permite**, **o que cada aula usa** e **a adaptação** quando o serviço não está liberado.

> **Fonte:** *AWS Academy Learner Lab – Foundation Services* (documento oficial da AWS, versão © 2021, disponível no README do próprio Learner Lab). A AWS avisa que "as restrições estão sujeitas a mudança": **confira a lista atual no README do seu Learner Lab**.

### Limites por serviço

| Restrição | Valor | Onde impacta |
|---|---|---|
| Regiões | Só **us-east-1** e **us-west-2** (o curso usa us-east-1) | Todas as aulas |
| Sessão | 4 h; ao fim, EC2 é **parada** (IP público muda) e as credenciais expiram | Aulas 01, 02, 06 (`ExpiredToken`), 15 (build no dia) |
| Crédito | Orçamento fixo por aluno, visível no painel (`Used $X of $Y`) | Destruir tudo ao fim de cada laboratório |
| IAM | **Não** é possível criar usuários, grupos nem roles (só *service-linked roles*). Use **`LabRole`** e o perfil **`LabInstanceProfile`** | Aulas 05, 06, 08, 12, 13, 15 |
| EC2 | Tipos **nano a large**, só On-Demand (sem Spot), AMIs da Amazon, **máx. 9 instâncias e 32 vCPU simultâneas** por região; EBS até 100 GB (gp2/gp3/sc1/standard); chave `vockey` só em us-east-1 | Todas as aulas com EC2 |
| RDS | Tipos **nano a medium**, PostgreSQL/MySQL/MariaDB/Aurora, disco **gp2** até 100 GB, **sem Multi-AZ**, **sem enhanced monitoring**; se ficar parado 7 dias, a AWS religa | Aulas 05, 12, 13, 15 |
| Elastic Beanstalk | Tipos até large; trocar **service role → `LabRole`** e **instance profile → `LabInstanceProfile`** | Aula 12 |

### Serviço por serviço

| Serviço | Na lista oficial? | Aulas | Situação no curso |
|---|---|---|---|
| EC2, EBS, VPC, ELB, EC2 Auto Scaling | Sim | 02–07, 12, 15 | Tipos usados: t3.micro, t3.small, t3.medium (k3s, opcional), t3.large (agente, aula 11). Maior ASG: 4 instâncias |
| NAT Gateway / Elastic IP | Sim (VPC) | 04, 07 | Cobra por hora: o lab manda apagar ao fim da parte |
| S3, S3 Glacier | Sim (sem *vault lock*) | 03, 13, 15 | Ciclo de vida para Glacier IR: OK |
| IAM | Muito limitado | 05 | Aula 05 tenta `create-user` **de propósito** para mostrar o erro |
| Systems Manager (Parameter Store, Session Manager) | Sim | 05, 12, 13, 15 | `SecureString` com a chave padrão `aws/ssm` |
| KMS, Secrets Manager, STS | Sim | 03, 05, 12 | Criptografia com chaves gerenciadas pela AWS; Secrets Manager só comparado ao Parameter Store |
| RDS PostgreSQL | Sim, com limites | 05, 12, 13, 15 | db.t3.micro, **gp2**, Single-AZ. Multi-AZ fica **na teoria** (TA, slides) e como "próximo passo" no relatório |
| ECR | Sim | 08, 09 (opcional), 15 | Push com credenciais da sessão; pull na EC2 via `LabInstanceProfile` |
| Elastic Beanstalk | Sim | 12, 15 | Já configurado com `LabRole`/`LabInstanceProfile` |
| CloudWatch (métricas, logs, alarmes, painéis) | Sim | 14, 15 | — |
| SNS (e-mail) | Sim | 14, 15 | — |
| CloudTrail | Sim | 14 | Só `lookup-events` (histórico); nenhuma trail precisa ser criada |
| EventBridge (Scheduler), Lambda | Sim | 14 (bônus) | Agendamento de desligamento usando `LabRole` como role de execução; Lambda só na teoria |
| DynamoDB | Sim | 07 (teoria) | O lock do state usa `use_lockfile` (nativo no S3, Terraform ≥ 1.10): DynamoDB não é necessário |
| Glue (Data Catalog) | Sim | 13 | Crawler opcional com `LabRole`; a tabela é criada por DDL |
| **Athena** | **Só na variante *Associate Services*** | 13 | Se não estiver liberado: **plano B com DuckDB** no laboratório (mesmo SQL, lendo do S3) |
| Lightsail | Sim (tamanhos pequenos) | 12 (bônus) | Alternativa ao ECS Fargate no desafio extra |
| Rekognition, SageMaker | Sim | 13 (bônus), 11/13 (teoria) | — |
| Well-Architected Tool | Sim | 15 | Revisão por pilar no relatório final |
| **EKS, ECS, Fargate** | **Não** | 09 | O laboratório usa **kind** (local) e **k3s numa EC2** (opcional). EKS/ECS só na comparação escrita |
| **Bedrock** | **Não** | 11, 15 | Agente usa modelo **local** (Docker Model Runner). Bedrock só na comparação de custo/privacidade; implementar é bônus "se a conta tiver acesso" |
| **AWS Budgets, Cost Explorer, Cost Anomaly Detection, Compute Optimizer** | **Não** | 14 | Conceito no TA/slides; na prática: painel de crédito do Learner Lab, inventário por **tags** (`resourcegroupstaggingapi`) e **AWS Pricing Calculator** |
| **Fault Injection Service** | **Não** (e exige criar role) | 15 | Game day com injeção **manual** e bônus com script de caos (`terminate-instances`) |
| **Verified Permissions** | **Não** | 11 | Políticas Cedar avaliadas **localmente** no servidor MCP |
| **Route 53 / ACM** (domínio, HTTPS) | **Não** | 15 | Simplificação aceita: sem domínio/HTTPS, explicar como faria |
| GuardDuty, Security Hub, AWS Config, X-Ray, QuickSight | Não | 05, 14 (TA) | Só conceito; QuickSight no bônus "se disponível" com alternativa em CSV |

### Orçamento de instâncias no go-live (Aula 15)

O limite de **9 instâncias simultâneas** vale para tudo que estiver ligado na conta do aluno:

| Componente | Instâncias |
|---|---|
| App (Beanstalk/ASG), máximo do Auto Scaling | até 4 |
| Agente (EC2 t3.large) | 1 |
| Bastion ou instância de teste (se houver) | 1 |
| **Total máximo** | **6**, com folga para o game day |

Se o `max_size` do grupo passar de 6, o Auto Scaling vai falhar ao escalar durante a carga, e o erro aparece só no histórico de atividades do grupo.
