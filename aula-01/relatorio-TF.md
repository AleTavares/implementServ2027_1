# Relatório de Trabalho de Fixação — Aula 01

| Campo | Informação |
|---|---|
| **Instituição** | Centro Universitário UniFAAT |
| **Curso** | Análise e Desenvolvimento de Sistemas — 3º semestre |
| **Disciplina** | Implementação de Servidor e Nuvem (Cloud) |
| **Professor** | Alexandre Tavares |
| **Período** | 2027-1 |
| **Aula** | 01 de 15 — Kickoff: modelos de nuvem e AWS Learner Lab |
| **Módulo** | Abertura / Módulo 1 — Infraestrutura como Serviço |
| **Atividade** | TF 01 — Diagnóstico do cenário atual |
| **Modalidade** | Individual, extraclasse |
| **Prazo** | 1 semana após a aula (até 23h59 do dia anterior à aula seguinte) |

## 1. Contexto

A disciplina é conduzida por meio de um estudo de caso contínuo: a migração para a nuvem do sistema de pedidos de uma cooperativa agrícola fictícia da região de Atibaia (Cooperativa Colheita Viva), que hoje opera em um único computador local, sem redundância nem backup confiável. Cada aula resolve uma parte do problema e o projeto final consolida a solução no ambiente AWS Academy Learner Lab.

## 2. Objetivo do TF

Levar o aluno a analisar criticamente uma infraestrutura tradicional (*on-premises*), identificando seus riscos e transformando-os em requisitos objetivos para uma solução em nuvem. A atividade também verifica se o ambiente de trabalho do aluno (repositório de portfólio e acesso à AWS por linha de comando) está pronto para o restante do semestre.

## 3. Competências e habilidades desenvolvidas

- Diferenciar os modelos de serviço IaaS, PaaS e SaaS e aplicá-los a componentes de um sistema real.
- Aplicar o modelo de responsabilidade compartilhada da nuvem.
- Identificar e classificar riscos de infraestrutura (probabilidade × impacto).
- Redigir requisitos não funcionais mensuráveis (disponibilidade, recuperação, segurança, custo).
- Utilizar Git/GitHub e a AWS CLI em ambiente educacional.

## 4. Descrição da atividade

O aluno cria seu repositório público de portfólio (`unifaat_infra_portifolio`), executa localmente a aplicação do estudo de caso, realiza um teste de carga simples e elabora um documento de diagnóstico contendo: inventário de componentes, matriz de riscos, análise do teste de carga, requisitos da nova solução e matriz de responsabilidade indicando o modelo de serviço de nuvem proposto para cada componente.

## 5. Entrega esperada

| Artefato | Local |
|---|---|
| Repositório público com README, `.gitignore` e estrutura de pastas | GitHub do aluno |
| `docs/diagnostico.md` com 5 seções (componentes, ≥ 6 riscos, teste de carga, requisitos, matriz de responsabilidade) | Portfólio |
| Evidência de acesso à AWS pela CLI (identidade e zonas de disponibilidade) | Portfólio, pasta `aula-01/` |
| Arquivo `entrega.md` com links e evidências, enviado por Pull Request | Repositório da disciplina |

## 6. Critérios de avaliação

| Critério | Peso |
|---|:---:|
| Estrutura do portfólio | 15% |
| Componentes e riscos | 30% |
| Requisitos mensuráveis | 20% |
| Matriz de responsabilidade | 20% |
| Evidências | 15% |

A nota vai de 0 a 10, pela soma dos critérios. Não há nota mínima.

## 7. Recursos necessários

Computador com Git, Docker (Desktop ou Engine) e AWS CLI; conta GitHub; acesso ao AWS Academy Learner Lab. Não há consumo de crédito AWS nesta atividade.

## 8. Relação com o projeto final

O diagnóstico define os requisitos que a solução final (Aula 15) deverá cumprir e que serão usados pela banca para avaliar o go-live.
