"""API REST de uma aplicação de TODO list (Exercício 4.1 — IDP-TD 2026).

Contrato: tarefas {id, titulo, concluida} em memória, servidas em localhost:8000.
O store zera quando o processo reinicia (proposital: o autograder conta com estado limpo).
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="API de Tarefas (TODO list)")

# Store em memória. Zera quando o processo reinicia.
_tarefas: dict[int, dict] = {}
_proximo_id = 1


class TarefaIn(BaseModel):
    titulo: str


class TarefaUpdate(BaseModel):
    titulo: str
    concluida: bool


def _buscar(tarefa_id: int) -> dict:
    tarefa = _tarefas.get(tarefa_id)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefa


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/tarefas", status_code=201)
def criar(tarefa: TarefaIn):
    global _proximo_id
    nova = {"id": _proximo_id, "titulo": tarefa.titulo, "concluida": False}
    _tarefas[_proximo_id] = nova
    _proximo_id += 1
    return nova


@app.get("/tarefas")
def listar():
    return list(_tarefas.values())


@app.get("/tarefas/{tarefa_id}")
def ler(tarefa_id: int):
    return _buscar(tarefa_id)


@app.put("/tarefas/{tarefa_id}")
def atualizar(tarefa_id: int, dados: TarefaUpdate):
    tarefa = _buscar(tarefa_id)
    tarefa["titulo"] = dados.titulo
    tarefa["concluida"] = dados.concluida
    return tarefa
