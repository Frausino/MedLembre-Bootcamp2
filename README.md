# 💊 MedLembre

> **Controle de medicamentos e horários via CLI — para idosos, cuidadores e qualquer pessoa que precise de organização na gestão de remédios.**

---

## 🎯 Problema Real

Segundo a Organização Mundial da Saúde (OMS), a **não adesão ao tratamento medicamentoso** é responsável por cerca de 50% das falhas terapêuticas em pacientes crônicos. No Brasil, idosos com múltiplas comorbidades frequentemente utilizam 5 ou mais medicamentos diferentes — situação conhecida como **polifarmácia** — tornando o controle de horários uma tarefa complexa e propensa a erros.

Cuidadores e familiares também enfrentam dificuldade em manter registros confiáveis de quais remédios devem ser administrados, em que dose e em que horário.

## 💡 Proposta da Solução

O **MedLembre** é uma ferramenta CLI leve, sem dependências externas, que permite:

- cadastrar medicamentos com nome, dosagem e horários de administração;
- listar todos os medicamentos cadastrados;
- consultar quais remédios devem ser tomados em um determinado horário;
- remover medicamentos quando o tratamento for encerrado.

Os dados são persistidos localmente em JSON (`~/.medlembre_data.json`), sem necessidade de banco de dados ou conexão à internet.

## 👥 Público-alvo

- Idosos com autonomia para uso de terminal (ou com suporte de familiar)
- Cuidadores e técnicos de enfermagem domiciliar
- Qualquer pessoa que precise organizar rotinas de medicação

---

## ⚙️ Funcionalidades

| Comando    | Descrição                                      |
|------------|------------------------------------------------|
| `add`      | Cadastrar medicamento (nome, dosagem, horários)|
| `list`     | Listar todos os medicamentos cadastrados       |
| `remove`   | Remover medicamento pelo ID                    |
| `check`    | Ver medicamentos do horário atual ou informado |

---

## 🛠️ Tecnologias

- **Python 3.11+** — sem dependências externas de runtime
- **pytest** + **pytest-cov** — testes automatizados com cobertura
- **Ruff** — linting e formatação
- **GitHub Actions** — pipeline de CI

---

## 📦 Instalação

### Pré-requisitos

- Python 3.11 ou superior
- pip

### Passos

```bash
# Clone o repositório
git clone https://github.com/Frausino/MedLembre-Bootcamp2
cd medlembre

# Crie e ative um ambiente virtual
python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Linux/macOS
source .venv/bin/activate

# Instale o projeto
pip install -e .
```

---

## ▶️ Execução

```bash
# Adicionar medicamento
medlembre add "Losartana" "1 comprimido" 08:00 20:00

# Adicionar com múltiplos horários
medlembre add "Metformina" "2 comprimidos" 08:00 12:00 20:00

# Listar todos os medicamentos
medlembre list

# Ver o que deve ser tomado agora
medlembre check

# Ver o que deve ser tomado às 08:00
medlembre check --time 08:00

# Remover medicamento pelo ID
medlembre remove 1

# Ver versão
medlembre --version
```

### Exemplo de saída

```
$ medlembre add "Atenolol" "1 comprimido" 08:00
✅ Medicamento adicionado (ID 1): Atenolol — 1 comprimido às 08:00

$ medlembre list
ID    Nome                      Dosagem              Horários
-----------------------------------------------------------------
1     Atenolol                  1 comprimido         08:00
2     Metformina                2 comprimidos        08:00, 12:00, 20:00

$ medlembre check --time 08:00
⏰ Medicamentos para 08:00:
   • Atenolol — 1 comprimido
   • Metformina — 2 comprimidos
```

---

## 🧪 Testes

```bash
# Instale as dependências de desenvolvimento
pip install -e ".[dev]"

# Rodar todos os testes
pytest

# Com relatório de cobertura
pytest --cov=src/medlembre --cov-report=term-missing
```

# Para gerar o relatório XML rode este comando na pasta do projeto:

pytest --cov=src/medlembre --cov-report=xml:reports/coverage.xml --junitxml=reports/junit.xml
```

---

## 🔍 Linting

```bash
# Verificar problemas de estilo e qualidade
ruff check src/ tests/

# Verificar formatação
ruff format --check src/ tests/

# Corrigir automaticamente o que for possível
ruff check --fix src/ tests/
```

---

## 🔄 CI — GitHub Actions

A pipeline executa automaticamente em todo `push` e `pull_request` para `main`:

1. Instalação do ambiente Python (3.11 e 3.12)
2. Instalação das dependências de desenvolvimento
3. Lint com Ruff
4. Testes automatizados com cobertura
5. Verificação de formatação

Ver `.github/workflows/ci.yml` para detalhes.

---

## 🌐 Interface Web (Frontend)

O projeto inclui uma interface web estática em `frontend/index.html` que demonstra visualmente todas as funcionalidades da CLI. Não requer servidor — basta abrir o arquivo no navegador.

```bash
# Abrir no navegador (Windows)
start frontend/index.html

# Linux/macOS
open frontend/index.html
```

Funcionalidades do frontend: relógio em tempo real com destaque dos medicamentos da hora, cadastro com múltiplos horários, painel de resumo com próximas doses, remoção interativa e persistência via localStorage.

---

## 🤝 Contribuindo

Veja [CONTRIBUTING.md](CONTRIBUTING.md) para instruções de como contribuir com o projeto.

---

## 📁 Estrutura do Projeto

```
medlembre/
├── src/
│   └── medlembre/
│       ├── __init__.py     # versão do pacote
│       ├── cli.py          # interface de linha de comando
│       ├── core.py         # regras de negócio
│       └── storage.py      # persistência JSON
├── tests/
│   ├── __init__.py
│   ├── test_core.py        # testes unitários (17 testes)
│   └── test_cli.py         # testes de integração CLI (19 testes)
├── frontend/
│   └── index.html          # interface web estática
├── .github/
│   └── workflows/
│       └── ci.yml          # pipeline de CI
├── .gitignore
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── pyproject.toml          # metadados, dependências, configuração de ferramentas
└── README.md
```

---

## 📌 Versão

**1.0.0** — ver [CHANGELOG.md](CHANGELOG.md) para histórico de mudanças.

---

## 👤 Autor

**Seu Nome**  
Repositório: https://github.com/Frausino/MedLembre-Bootcamp2
