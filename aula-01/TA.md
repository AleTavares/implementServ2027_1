# TA — Aula 01: Computação em nuvem, modelos de serviço e o problema da cooperativa

> **Trabalho Anterior à aula.** Leia o texto, depois responda às 5 questões no AVA. Tempo estimado: 1h30.

## Objetivos da leitura

- Entender o que torna um serviço "nuvem" (e não só "hospedagem").
- Diferenciar IaaS, PaaS e SaaS pelo que **você** precisa gerenciar.
- Conhecer o modelo de responsabilidade compartilhada.
- Entender regiões, zonas de disponibilidade e formas de cobrança.
- Conhecer o problema que vamos resolver durante o semestre.

---

## 1. O problema que vamos resolver

A **Cooperativa Colheita Viva** reúne 120 pequenos produtores da região de Atibaia. Morangos, flores, hortaliças, mel e geleias são vendidos pela internet por meio do **Colheita**, um sistema de pedidos em Python desenvolvido anos atrás por um parente de um cooperado.

O Colheita roda num computador de mesa comprado em 2016, que fica embaixo de uma mesa na sala dos fundos da cooperativa. O banco de dados é um arquivo SQLite. As fotos dos produtos ficam numa pasta do disco. O backup é um pendrive que o tesoureiro leva para casa às sextas-feiras.

![Cenário atual da cooperativa](img/cenario-atual.svg)

*Figura 1 — O cenário atual: tudo depende de uma máquina, de uma pessoa e de uma tomada.*

Dois incidentes recentes mostram o tamanho do risco:

1. **Festa do Morango.** No sábado da festa, o tráfego foi dez vezes o normal. O PC não aguentou e o site ficou 9 horas fora do ar justamente no dia de maior venda do ano.
2. **Queda de energia.** Duas semanas depois, uma queda de energia corrompeu o arquivo do banco. O último backup que funcionava tinha 11 dias. Pedidos se perderam e clientes ficaram sem resposta.

Esses problemas não são de programação: o código do Colheita funciona. São problemas de **infraestrutura**: onde a aplicação roda, como os dados são guardados, como o sistema cresce, como se recupera de falhas e quem tem acesso a quê. É disso que trata esta disciplina.

A diretoria decidiu migrar o sistema para a nuvem pública, exigindo que toda a infraestrutura seja reproduzível e que o custo seja controlado. Também quer um **assistente de IA** para responder aos produtores, com uma condição do tesoureiro: o agente não pode apagar nada, não pode ver senhas e tudo o que ele fizer precisa ficar registrado.

Antes de começar a migração, precisamos de vocabulário comum.

## 2. O que é computação em nuvem

O termo "nuvem" é usado para quase tudo, o que gera confusão. A definição mais aceita é a do **NIST** (National Institute of Standards and Technology, dos EUA), publicada no documento SP 800-145. Para o NIST, computação em nuvem é um modelo que permite acesso conveniente e sob demanda, pela rede, a um conjunto compartilhado de recursos computacionais configuráveis (redes, servidores, armazenamento, aplicações e serviços), que podem ser provisionados e liberados rapidamente com mínimo esforço de gerenciamento.

O NIST descreve **cinco características essenciais**:

| Característica | O que significa | Exemplo na cooperativa |
|---|---|---|
| **Autoatendimento sob demanda** | O cliente provisiona recursos sozinho, sem interação humana com o provedor | Criar um servidor em 2 minutos pelo console, sem ligar para ninguém |
| **Amplo acesso pela rede** | Recursos acessíveis pela rede por mecanismos padrão | Gerenciar tudo por navegador, CLI ou API |
| **Pool de recursos** | Recursos físicos compartilhados entre vários clientes (*multi-tenancy*), alocados dinamicamente | A VM da cooperativa roda num servidor físico que também atende outros clientes, isolada deles |
| **Elasticidade rápida** | Capacidade aumenta e diminui rapidamente, muitas vezes de forma automática | Mais servidores no sábado da Festa do Morango, menos na segunda-feira |
| **Serviço medido** | O uso é medido e cobrado (por segundo, GB, requisição) | Pagar só pelas horas em que o servidor ficou ligado |

Um servidor alugado por mês num datacenter, contratado por e-mail, com prazo de dias para ser entregue e sem possibilidade de crescer sozinho, **não é nuvem** no sentido do NIST: falta autoatendimento, elasticidade e medição fina.

### 2.1 Modelos de implantação

O NIST também define **onde** a nuvem está e **para quem**:

- **Nuvem pública:** infraestrutura de um provedor (AWS, Microsoft Azure, Google Cloud, Oracle, entre outros), compartilhada por muitos clientes.
- **Nuvem privada:** infraestrutura de nuvem operada para uma única organização, no datacenter dela ou de terceiros (por exemplo, com OpenStack).
- **Nuvem comunitária:** compartilhada por organizações com interesses comuns (por exemplo, órgãos de governo).
- **Nuvem híbrida:** combinação de duas ou mais das anteriores, integradas. Um caso comum é manter um sistema legado no datacenter próprio e usar a nuvem pública para picos ou para novos serviços.

A cooperativa não tem datacenter nem equipe para operar uma nuvem privada. A escolha natural é a **nuvem pública**.

## 3. Modelos de serviço: IaaS, PaaS e SaaS

A pergunta mais útil para entender os modelos de serviço é: **o que eu ainda preciso gerenciar?** Pense em uma aplicação como uma pilha de camadas: rede, armazenamento, servidores físicos, virtualização, sistema operacional, middleware, runtime (por exemplo, o Python), dados e a aplicação em si.

![Modelos de serviço](img/modelos-servico.svg)

*Figura 2 — Em laranja, o que a cooperativa gerencia em cada modelo; em azul, o que o provedor gerencia.*

- **On-premises (no local):** você gerencia tudo, do cabo de rede ao código. É o caso atual da cooperativa.
- **IaaS — Infraestrutura como Serviço:** o provedor entrega servidores virtuais, discos e redes. Você instala e mantém o sistema operacional, o runtime e a aplicação. Exemplos: **Amazon EC2** (máquinas virtuais), **Amazon EBS** (discos), **Amazon VPC** (redes). Oferece o maior controle e também o maior esforço operacional. É o tema do Módulo 1 (Aulas 02 a 05).
- **PaaS — Plataforma como Serviço:** você entrega o código e os dados; a plataforma cuida de SO, patches, runtime, balanceamento e escala. Exemplos: **AWS Elastic Beanstalk**, **Amazon RDS** (banco gerenciado), Google App Engine, Azure App Service. Tema do Módulo 5 (Aula 12).
- **SaaS — Software como Serviço:** o software está pronto. Você só configura e usa. Exemplos: Gmail, Microsoft 365, Salesforce, Amazon WorkMail.

Não existe modelo "melhor". Existe o adequado ao problema. IaaS faz sentido quando você precisa de controle sobre o SO ou quando a aplicação não se encaixa numa plataforma. PaaS faz sentido quando a equipe é pequena e quer focar na aplicação. SaaS faz sentido quando o problema é comum (e-mail, planilhas, CRM) e não é o diferencial do negócio. A cooperativa, por exemplo, deveria usar SaaS para e-mail e não instalar um servidor de e-mail.

Hoje existem também modelos mais específicos, como **CaaS** (contêineres como serviço, por exemplo Amazon ECS/EKS) e **FaaS** ou *serverless* (funções como serviço, por exemplo AWS Lambda). Eles se posicionam entre IaaS e PaaS e aparecem ao longo do curso.

## 4. Modelo de responsabilidade compartilhada

Migrar para a nuvem **não** transfere toda a responsabilidade de segurança para o provedor. A AWS resume a divisão assim:

- **A AWS é responsável pela segurança DA nuvem:** instalações físicas, hardware, hipervisor, rede global, os serviços gerenciados em si.
- **O cliente é responsável pela segurança NA nuvem:** seus dados, contas e permissões (IAM), configuração de rede e firewalls, sistema operacional das VMs, criptografia, aplicações.

A linha que separa as responsabilidades se move conforme o modelo de serviço. Numa instância EC2 (IaaS), aplicar patches de segurança no Linux é responsabilidade do cliente. No Amazon RDS (PaaS), quem aplica patches no banco é a AWS, mas quem decide se o banco fica acessível pela internet é o cliente.

A maioria dos incidentes de segurança em nuvem pública não vem de falhas do provedor, e sim de **configuração errada do cliente**: buckets públicos, portas abertas para o mundo, credenciais publicadas no GitHub, permissões amplas demais. Vamos tratar cada um desses pontos ao longo do semestre.

## 5. Infraestrutura global: regiões e zonas de disponibilidade

Os provedores organizam sua infraestrutura em camadas geográficas. Na AWS:

- **Região:** área geográfica independente, como `us-east-1` (Norte da Virgínia, EUA) ou `sa-east-1` (São Paulo). Cada região tem vários datacenters e, em geral, os dados não saem dela sem que você mande.
- **Zona de disponibilidade (AZ):** um ou mais datacenters dentro de uma região, com energia, refrigeração e rede independentes, ligados às outras AZs da região por rede de baixa latência. Exemplos: `us-east-1a`, `us-east-1b`.
- **Pontos de presença (edge locations):** locais espalhados pelo mundo usados por serviços de CDN e DNS para ficar perto dos usuários.

A regra prática para sistemas importantes é distribuir a aplicação em **pelo menos duas AZs**. Se uma AZ tiver problema (falta de energia, falha de rede), a outra continua atendendo. Foi exatamente isso que faltou à cooperativa: um único PC é uma "zona de disponibilidade" de uma máquina só.

A escolha da região considera: **latência** até os usuários, **preço** (varia entre regiões), **serviços disponíveis** (nem toda região tem todos os serviços) e **requisitos legais**, como a LGPD. No nosso curso, por limitação do ambiente educacional, usaremos `us-east-1`.

## 6. Modelo econômico: de CAPEX para OPEX

Comprar um servidor é **CAPEX** (despesa de capital): paga-se tudo adiantado, o equipamento deprecia e a capacidade é fixa. Se a demanda cresce, falta capacidade; se diminui, sobra máquina parada. A nuvem transforma esse gasto em **OPEX** (despesa operacional): paga-se pelo uso.

As formas de cobrança mais comuns de computação na AWS são:

| Modelo | Como funciona | Quando usar |
|---|---|---|
| **Sob demanda** | Paga por segundo ou hora, sem compromisso | Testes, laboratórios, cargas imprevisíveis |
| **Savings Plans / Instâncias reservadas** | Compromisso de uso por 1 ou 3 anos em troca de desconto | Cargas estáveis e previsíveis |
| **Spot** | Usa capacidade ociosa com grande desconto, mas pode ser interrompida com aviso curto | Processamento em lote, tarefas tolerantes a interrupção |

O outro lado da moeda: na nuvem, **o desperdício também é cobrado**. Um servidor esquecido ligado, um disco órfão ou um balanceador sem uso geram conta todo mês. Por isso controle de custos (FinOps) é parte do trabalho de infraestrutura e será tema da Aula 14.

## 7. O ambiente do curso: AWS Academy Learner Lab

Usaremos o **AWS Academy Learner Lab**, um ambiente educacional que dá a cada aluno uma conta AWS real com crédito limitado. Ele tem regras próprias que você precisa conhecer:

- A sessão dura **4 horas**. Ao expirar, instâncias EC2 são paradas e as credenciais temporárias mudam.
- Recursos **persistem** entre sessões. Um banco de dados ligado continua cobrando mesmo com o laboratório fechado.
- O crédito vale para o **semestre inteiro**. Se acabar, a conta é bloqueada e os recursos são apagados.
- O IAM é restrito: não é possível criar usuários ou roles. Usaremos a role pronta **`LabRole`**.

O guia completo está em [`docs/learner-lab.md`](../docs/learner-lab.md).

## 8. Como vamos trabalhar

Cada aluno mantém um repositório público, **`unifaat_infra_portifolio`**, com uma pasta por aula. Ali ficam scripts, código Terraform, Dockerfiles, documentação e evidências. A cada Trabalho de Fixação, o aluno abre um Pull Request no repositório da disciplina contendo apenas um arquivo `entrega.md`, com o link do portfólio e as evidências.

Essa forma de trabalho imita o mercado: infraestrutura moderna é **código versionado e revisado**, não cliques esquecidos num console. Ao final do semestre, o portfólio mostra a evolução completa da solução e serve como vitrine profissional.

---

## Questões

**1.** Uma empresa contrata por e-mail um servidor dedicado num datacenter, com entrega em 5 dias úteis, preço fixo mensal e capacidade que só muda mediante novo contrato. Segundo o NIST, quais características de computação em nuvem **faltam** nesse serviço?

- a) Apenas serviço medido, já que o preço é fixo.
- b) Autoatendimento sob demanda, elasticidade rápida e serviço medido.
- c) Amplo acesso pela rede e pool de recursos.
- d) Nenhuma: todo servidor acessível pela internet é nuvem.
- e) Apenas multi-tenancy.

**2.** A cooperativa quer usar e-mail corporativo, rodar o Colheita sem precisar cuidar de patches do sistema operacional e, para um sistema legado específico, manter controle total sobre o SO. Qual combinação de modelos de serviço atende melhor a cada necessidade, nessa ordem?

- a) PaaS, IaaS, SaaS
- b) IaaS, SaaS, PaaS
- c) SaaS, PaaS, IaaS
- d) IaaS, IaaS, IaaS
- e) SaaS, IaaS, PaaS

**3.** Um desenvolvedor da cooperativa cria uma instância EC2 com Linux e não aplica atualizações de segurança por um ano. A instância é invadida por uma vulnerabilidade conhecida. Pelo modelo de responsabilidade compartilhada:

- a) A responsabilidade é dividida igualmente entre AWS e cliente.
- b) Não há responsável, pois a vulnerabilidade era pública.
- c) A responsabilidade é da AWS, pois a imagem do Linux foi fornecida por ela.
- d) A responsabilidade é do cliente, pois em IaaS o sistema operacional convidado é gerenciado por ele.
- e) A responsabilidade é da AWS, pois o servidor físico é dela.

**4.** Sobre regiões e zonas de disponibilidade (AZs) da AWS, assinale a alternativa correta:

- a) AZs de uma região compartilham a mesma fonte de energia para reduzir custos.
- b) Uma AZ é um conjunto de regiões em um mesmo continente.
- c) Todas as regiões oferecem exatamente os mesmos serviços pelo mesmo preço.
- d) Distribuir a aplicação em duas AZs da mesma região protege contra a falha de um datacenter isolado.
- e) Edge locations são o local onde as instâncias EC2 são executadas.

**5.** A cooperativa trocou a compra de um novo servidor por instâncias sob demanda na nuvem. Qual afirmação descreve corretamente a mudança e um risco associado?

- a) Passou para o modelo Spot, que nunca é interrompido.
- b) Passou de OPEX para CAPEX; o risco é a depreciação do equipamento.
- c) Passou de CAPEX para OPEX; o risco é pagar por recursos esquecidos ligados.
- d) Passou de CAPEX para OPEX; não há riscos de custo, pois a nuvem é sempre mais barata.
- e) Continua CAPEX, pois a nuvem exige contrato anual.

---

## Referências

- MELL, P.; GRANCE, T. **The NIST Definition of Cloud Computing** (SP 800-145). NIST, 2011. Disponível em: <https://csrc.nist.gov/pubs/sp/800/145/final>.
- AMAZON WEB SERVICES. **Overview of Amazon Web Services** (whitepaper). Disponível em: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/introduction.html>.
- AMAZON WEB SERVICES. **Shared Responsibility Model**. Disponível em: <https://aws.amazon.com/compliance/shared-responsibility-model/>.
- AMAZON WEB SERVICES. **Regions and Availability Zones**. Disponível em: <https://aws.amazon.com/about-aws/global-infrastructure/regions_az/>.
- AMAZON WEB SERVICES. **Types of Cloud Computing**. Disponível em: <https://aws.amazon.com/types-of-cloud-computing/>.
- AWS ACADEMY. **Learner Lab — Student Guide**. Disponível no próprio Learner Lab (botão *Readme*).
- ERL, T.; BARCELÓ MONROY, E. **Cloud Computing: Concepts, Technology, Security, and Architecture**. 2. ed. Pearson, 2023.
- VERAS, M. **Computação em Nuvem**. Rio de Janeiro: Brasport, 2015.
