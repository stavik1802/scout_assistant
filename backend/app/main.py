# backend/app/main.py
from fastapi import FastAPI
from .schemas import ScoutReq
from .graph import graph
from .db import save_run   

app = FastAPI(title="Scout Assistant MVP")

@app.post("/scout_player")
def scout_player(req: ScoutReq):
    result = graph.invoke({"query": req.dict()})
    try:
        run_id = save_run(result)
        result.setdefault("meta", {})["run_id"] = run_id
    except Exception as e:
        result.setdefault("meta", {})["db_error"] = str(e)
    return result

@app.get("/")
def root():
    return {"ok": True}
