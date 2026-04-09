# Changelog

Todas as mudanças relevantes deste projeto seguem o padrão [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/)
e o versionamento [Semantic Versioning](https://semver.org/lang/pt-BR/).

## [1.0.0] - 2025-01-01

### Adicionado
- Comando `add` para cadastrar medicamentos com nome, dosagem e horários
- Comando `list` para listar todos os medicamentos cadastrados
- Comando `remove` para remover um medicamento pelo ID
- Comando `check` para visualizar medicamentos do horário atual ou de um horário específico
- Persistência em arquivo JSON local (`~/.medlembre_data.json`)
- Validação de horários no formato HH:MM
- Suporte a múltiplos horários por medicamento
- Pipeline de CI com GitHub Actions (lint + testes)
- Cobertura de testes unitários com pytest
