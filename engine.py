# engine.py
from __future__ import annotations
import asyncio
from typing import Dict, Any

from poke_env.ps_client.server_configuration import LocalhostServerConfiguration
from poke_env.player.player import Player
from poke_env.teambuilder.teambuilder import Teambuilder



class FixedTeam(Teambuilder):
    """Simple teambuilder that always returns the same team string."""
    def __init__(self, team_str: str):
        super().__init__()
        self._team = team_str

    def yield_team(self) -> str:
        return self._team


class PolicyPlayer(Player):
    """Starter policy: random choices. Swap choose_move() for your policy later."""
    def choose_move(self, battle):
        return self.choose_random_move(battle)


async def play_series(
    team_a: str,
    team_b: str,
    n_games: int = 5,
    max_concurrent: int = 1,
    battle_format: str = "customgame",
    
) -> Dict[str, Any]:
    """
    Run n_games between Team A and Team B with simple policies.
    Later:
      - make a subclass ExploitBot(Player) that prioritizes certain moves,
      - replace PolicyPlayer with your learned counter-policy.
    """
    server_cfg = LocalhostServerConfiguration
    print("Using format:", battle_format, "| sending team:", battle_format != "gen9randombattle")
    if battle_format == "gen9randombattle":
        team_a = ""
        team_b = ""


    if(battle_format=="gen9randombattle"):
        p1 = PolicyPlayer(
            battle_format=battle_format,
            server_configuration=server_cfg,
        )
        p2 = PolicyPlayer(
            battle_format=battle_format,
            server_configuration=server_cfg,
        )
    
    else:
        p1 = PolicyPlayer(
            battle_format=battle_format,
            team=FixedTeam(team_a),
            server_configuration=server_cfg,
        )
        p2 = PolicyPlayer(
            battle_format=battle_format,
            team=FixedTeam(team_b),
            server_configuration=server_cfg,
        )
    print("p1 has team?", hasattr(p1, "team") and p1.team is not None)
    print("p2 has team?", hasattr(p2, "team") and p2.team is not None)
    
    

    await p1.battle_against(p2, n_battles=n_games)
    print("finished:",p1.n_finished_battles, p2.n_finished_battles)
    print("wins:", p1.n_won_battles, p2.n_won_battles)
    results = {
        "p1_wins": p1.n_won_battles,
        "p2_wins": p2.n_won_battles,
        "ties": n_games - (p1.n_won_battles + p2.n_won_battles),
    
    } 
    return results
