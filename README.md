# Exercício 4.1 — API REST de uma aplicação de TODO list (POST/GET/PUT)

**Aluno:** Joaquim Carvalho Filho
**Disciplina:** IDP-TD 2026
**Framework usado:** FastAPI + Uvicorn

---

## O que esta API faz

API REST que serve de **backend de uma aplicação de TODO list**. Ela gerencia
**tarefas** (`{id, titulo, concluida}`), com armazenamento em memória, rodando em
`http://localhost:8000`. Implementa POST (criar), GET (ler) e PUT (atualizar),
seguindo o contrato do tutorial 4.1.

## Estrutura

- [app/main.py](app/main.py) — implementação da API
- [requirements.txt](requirements.txt) — dependências (`fastapi`, `uvicorn`)
- [`.autograde-exercise`](.autograde-exercise) — marcador do autograder (conteúdo: `4.1`)

## Como rodar

```bash
pip install -r requirements.txt
uvicorn app.main:app --port 8000
```

## Como validar

Com a API rodando (recém-reiniciada, store vazio), em outro terminal dentro do repo:

```bash
autograde validar 4.1
```

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| GET | `/health` | liveness — `{"status":"ok"}` |
| POST | `/tarefas` | cria tarefa a partir de `{"titulo": "..."}` → `201` |
| GET | `/tarefas/{id}` | lê uma tarefa (`404` se não existe) |
| GET | `/tarefas` | lista todas |
| PUT | `/tarefas/{id}` | atualiza `titulo` e `concluida` (`404` se não existe) |

## Decisões de implementação

- **FastAPI**: valida o corpo das requisições com Pydantic (um POST sem `titulo`
  ou um PUT com `concluida` que não é booleano recebe `422` automaticamente) e
  gera a documentação interativa em `/docs`, de graça.
- **Store**: um `dict[int, dict]` em memória, indexado pelo `id`, mais um contador
  `_proximo_id` que começa em `1`. Buscar por `id` é O(1) e o estado zera a cada
  reinício, como o contrato pede.
- **404**: uma função `_buscar()` centraliza a busca e lança
  `HTTPException(404)` quando o `id` não existe, e é reutilizada pelo GET e pelo PUT.
- **PUT** substitui o recurso inteiro (`titulo` e `concluida`), que é a semântica
  REST do verbo; uma atualização parcial seria um `PATCH`.

A API é um **contrato**: o cliente (o autograder, ou o MCP server do 4.2) só
conhece as rotas, os verbos e o formato JSON, nunca a implementação.
*Padronize a interface, não a implementação.*
