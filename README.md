# CalculadoraEmprestimo

Módulo em Python com regras de negócio para gerenciamento de empréstimos e cálculo de multas por atraso em uma biblioteca universitária.

## Funcionalidades

- **Elegibilidade e prazo de empréstimo (`validar_emprestimo`):** valida o perfil do usuário (`GRADUACAO`, `POS_GRADUACAO` ou `PROFESSOR`), bloqueia solicitações com pendências ou acima do limite simultâneo (3, 5 e 10 livros, respectivamente) e retorna o prazo de devolução (15, 30 ou 45 dias).
- **Cálculo de multa por atraso (`calcular_multa`):** calcula a multa em `Decimal` com isenção de 0 a 3 dias, R$ 2,50/dia de 4 a 10 dias (contando desde o 1º dia), R$ 25,00 + R$ 5,00 por dia excedente acima de 10 dias e teto máximo de R$ 150,00.

## Tecnologias Utilizadas

- Python 3
- Pytest
- Pytest-cov
- Pylint

## Requisitos

- Python 3.10 ou superior
- `pip` e `venv`

## Instalação

Crie e ative um ambiente virtual e instale as dependências:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Execução dos Testes

```bash
pytest
```

## Verificação de Cobertura (Linhas e Ramos)

```bash
pytest --cov=src --cov-branch --cov-report=term-missing
```

Para gerar também os relatórios em HTML (`htmlcov/`) e JSON (`coverage.json`):

```bash
pytest --cov=src --cov-branch --cov-report=term-missing --cov-report=html --cov-report=json
```

## Análise Estática

```bash
pylint src tests
```
