# Entregas dos Trabalhos de Fixação (TF)

Esta pasta é a **única** parte do repositório que recebe Pull Requests dos alunos. Cada PR traz **um único arquivo**: `entregas/aula-XX/SEU-RA/entrega.md`.

O trabalho em si (código, Terraform, Dockerfiles, prints) fica no **seu** repositório público **`unifaat_infra_portifolio`**, na pasta `aula-XX/`. O `entrega.md` só aponta para ele e resume as evidências.

---

## Preparação (uma vez no semestre)

1. Crie o repositório **`unifaat_infra_portifolio`** no seu GitHub (público). Estrutura em [docs/portfolio.md](../docs/portfolio.md).
2. Faça um **fork** deste repositório (`AleTavares/implementServ2027_1`) para a sua conta.
3. Clone o fork:

   ```bash
   git clone git@github.com:SEU-USUARIO/implementServ2027_1.git
   cd implementServ2027_1
   git remote add upstream https://github.com/AleTavares/implementServ2027_1.git
   ```

## A cada TF

### 1. Publique o trabalho no portfólio

```bash
cd unifaat_infra_portifolio
git checkout -b feature/aula-XX-descricao
# ... desenvolva em aula-XX/ ...
git add aula-XX/
git commit -m "feat(aula-XX): descrição curta"
git checkout main
git merge feature/aula-XX-descricao
git push origin main feature/aula-XX-descricao
```

### 2. Registre a entrega no fork da disciplina

```bash
cd implementServ2027_1
git checkout main
git pull upstream main            # traz as aulas novas
git checkout -b entregas/aula-XX/SEU-RA
mkdir -p entregas/aula-XX/SEU-RA
# crie entregas/aula-XX/SEU-RA/entrega.md usando o modelo do TF.md da aula
git add entregas/aula-XX/SEU-RA/entrega.md
git commit -m "feat(aula-XX): entrega TF - RA SEU-RA"
git push -u origin entregas/aula-XX/SEU-RA
```

### 3. Abra o Pull Request

| Campo | Valor |
|---|---|
| **Base** | `AleTavares/implementServ2027_1` → `main` |
| **Compare** | `SEU-USUARIO/implementServ2027_1` → `entregas/aula-XX/SEU-RA` |
| **Título** | `[Aula XX] RA: SEU-RA` |
| **Descrição** | Preenchida automaticamente pelo template; marque o checklist |

Exemplo de título: `[Aula 04] RA: 2027101234`

---

## Regras do PR

1. O PR contém **somente** `entregas/aula-XX/SEU-RA/entrega.md`. Qualquer arquivo fora de `entregas/` **bloqueia o PR automaticamente** (verificação "Validar entrega").
2. **Um PR por aula.** Para corrigir, faça novo commit na mesma branch: o PR se atualiza sozinho. A exceção é o PR recusado por causa do RA (regra 5).
3. O link do portfólio deve abrir sem login (repositório **público**) e apontar para a pasta da aula na branch `main`.
4. **Só o RA, sem o nome.** Este repositório é público: não ponha o seu nome no título, no `entrega.md` nem na mensagem do commit. O RA vai em **três lugares**, sempre igual e só com números: a pasta, o título do PR e a linha `**RA:**` do `entrega.md`.
5. **Confira o RA antes de abrir o PR.** O PR é **recusado e fechado automaticamente** se os três não baterem ou se o RA já tiver sido usado por outra conta. Nesse caso, corrija na mesma branch e abra um PR novo. Use a **mesma conta do GitHub** o semestre inteiro.
6. **Nunca** inclua credenciais, chaves `.pem`, `terraform.tfvars`, `*.tfstate` ou tokens, nem no `entrega.md` nem no portfólio.
7. Evidências devem ser **suas** e da **sua** conta do Learner Lab. Prints sem data/hora ou sem identificação (prompt, nome do recurso com seu RA) podem ser recusados. Os prints **não** podem mostrar o seu nome: o console da AWS o exibe no canto superior direito, então corte ou cubra essa parte.
8. **Prazo:** 1 semana após a aula (até 23h59 do dia anterior à aula seguinte). TF atrasado é aceito por mais 1 semana, com desconto de 30%. O projeto final (Aula 15) tem prazo próprio: veja [docs/avaliacao.md](../docs/avaliacao.md). A data considerada é a do último commit no PR.
9. Antes de abrir o PR, confirme que destruiu os recursos do laboratório no Learner Lab (o crédito é único para o semestre).

## Modelo genérico do `entrega.md`

Cada `TF.md` traz o modelo específico da aula. A base comum é:

```markdown
# Entrega — Aula XX: TÍTULO

**RA:** 0000000000
**Data:** AAAA-MM-DD

## Repositório

- Portfólio: https://github.com/SEU-USUARIO/unifaat_infra_portifolio
- Pasta da aula: https://github.com/SEU-USUARIO/unifaat_infra_portifolio/tree/main/aula-XX

## Checklist
- [ ] item 1
- [ ] item 2

## Evidências
(prints ou trechos de saída de comandos)

## Uso de IA
(onde usou, qual ferramenta, o que revisou/corrigiu)

## Reflexão
(3 a 5 linhas: o que aprendeu, o que deu errado, o que faria diferente)
```
