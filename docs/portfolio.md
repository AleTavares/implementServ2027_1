# Portfólio do aluno: `unifaat_infra_portifolio`

Cada aluno cria **um** repositório público no próprio GitHub chamado exatamente **`unifaat_infra_portifolio`**. Ele guarda tudo o que você constrói no semestre e é o que o professor avalia na prova prática.

## Criação (Aula 01)

```bash
# no GitHub: New repository → nome: unifaat_infra_portifolio → Public → Add README
git clone git@github.com:SEU-USUARIO/unifaat_infra_portifolio.git
cd unifaat_infra_portifolio
```

## Estrutura obrigatória

```
unifaat_infra_portifolio/
├── README.md                  # Quem é você, índice das aulas, status de cada entrega
├── .gitignore                 # Terraform, Python, chaves, credenciais (modelo abaixo)
├── docs/
│   ├── diagnostico.md         # Aula 01: cenário atual da cooperativa
│   ├── decisoes.md            # Registro de decisões de arquitetura (ADR curto), atualizado a cada aula
│   └── img/                   # Diagramas e prints de evidência
├── aula-01/
│   └── README.md              # O que foi feito, como reproduzir, evidências
├── aula-02/
│   ├── README.md
│   └── ...                    # scripts, .tf, Dockerfile, manifests etc.
├── ...
├── aula-15/
└── projeto-final/             # Composição final usada no go-live (Aula 15)
```

### Regras

1. **Uma pasta por aula** (`aula-01` … `aula-15`), sempre com um `README.md` contendo: objetivo, passos para reproduzir, evidências (prints/outputs) e o que aprendeu.
2. Trabalhe em branch `feature/aula-XX-descricao` e faça merge na `main` antes de entregar.
3. Commits pequenos e descritivos (`feat(aula-04): vpc com 2 AZs`).
4. **Proibido** versionar: credenciais AWS, `*.pem`, `*.tfstate`, `terraform.tfvars` com senha, `.terraform/`, `.env`.
5. Evidências devem esconder dados sensíveis (ID da conta pode aparecer; chaves e tokens nunca).

### `.gitignore` mínimo

```gitignore
# Terraform
.terraform/
*.tfstate
*.tfstate.*
*.tfvars
!example.tfvars
crash.log
.terraform.tfstate.lock.info
tfplan

# Segredos
*.pem
*.ppk
.env
credentials
*.key

# Python
__pycache__/
.venv/
*.db

# SO
.DS_Store
Thumbs.db
```
