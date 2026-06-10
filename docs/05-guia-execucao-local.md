# Guia de Execucao Local

Este guia mostra como executar o RetailFlow Analytics do zero.

## 1. Abrir o Projeto no VS Code

Abra a pasta:

```text
retailflow-analytics
```

No terminal do VS Code, confirme que voce esta dentro da pasta correta:

```bash
pwd
```

## 2. Abrir o Docker Desktop

Abra o Docker Desktop antes de rodar comandos Docker.

Depois rode:

```bash
docker compose up -d
```

Esse comando sobe:

- PostgreSQL na porta `5434`.
- MinIO na porta `9000`.
- Console do MinIO na porta `9001`.

## 3. Criar Ambiente Python

No terminal PowerShell:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
```

Quando aparecer `(.venv)` no inicio da linha, o ambiente esta ativo.

## 4. Rodar Pipeline

```bash
python -m retailflow.run_pipeline
```

Resultado esperado:

```text
RetailFlow pipeline finished successfully.
Bronze tables loaded: 6
Data quality issues found: 4
Gold tables loaded: 4
```

## 5. Rodar Testes

```bash
pytest -q
```

Resultado esperado:

```text
4 passed
```

## 6. Rodar Lint

```bash
ruff check .
```

Resultado esperado:

```text
All checks passed!
```

## 7. Encerrar Containers

Quando quiser parar os servicos:

```bash
docker compose down
```

Se quiser apagar tambem os dados locais do PostgreSQL e MinIO:

```bash
docker compose down -v
```

Use `-v` apenas quando quiser reiniciar tudo do zero.
