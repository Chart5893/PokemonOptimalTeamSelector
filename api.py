# api.py
from __future__ import annotations
from fastapi import FastAPI
from pydantic import BaseModel
from engine import play_series

app = FastAPI()

class SimRequest(BaseModel):
    team_a: str
    team_b: str
    games: int = 100
    battle_format: str = "customgame"

@app.post("/simulate")
async def simulate(req: SimRequest):
    games = min(max(req.games, 1), 2000)  # simple safety cap
    stats = await play_series(req.team_a, req.team_b, games, battle_format=req.battle_format)
    return {"games": games, **stats}
