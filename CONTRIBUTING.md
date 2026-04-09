# Contribuindo com o MedLembre

Obrigado por considerar contribuir com este projeto!

## Como contribuir

1. Faça um fork do repositório
2. Crie uma branch a partir de `main`:
   ```bash
   git checkout -b feature/minha-feature
   ```
3. Faça suas alterações e escreva testes para o novo comportamento
4. Rode o lint e os testes localmente:
   ```bash
   ruff check src/ tests/
   pytest
   ```
5. Commit com uma mensagem clara:
   ```bash
   git commit -m "feat: descrição da mudança"
   ```
6. Abra um Pull Request descrevendo o que foi alterado e por quê

## Padrões

- **Estilo**: o projeto usa [Ruff](https://docs.astral.sh/ruff/) para linting e formatação
- **Commits**: siga o padrão [Conventional Commits](https://www.conventionalcommits.org/pt-br/)
- **Testes**: toda nova funcionalidade deve ter cobertura de testes

## Reportar bugs

Abra uma [Issue](../../issues) descrevendo o comportamento esperado vs. o observado.
