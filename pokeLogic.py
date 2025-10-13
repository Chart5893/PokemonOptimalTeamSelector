# logic.py
"""
Core logic layer for the AI and API.
This will handle:
- loading or training models
- generating moves based on the game state
- coordinating with the engine.py simulation
"""

import asyncio
from engine import play_series
from poke_env.player.player import Player


# Example: simple random policy for now
class SimpleAI(Player):
    def choose_move(self, battle):
        """Currently random; replace with your actual policy logic later."""
        return self.choose_random_move(battle)


async def test_ai(team_a: str, team_b: str):
    """Test your AI vs another policy."""
    # Use play_series from engine.py
    stats = await play_series(team_a, team_b, n_games=10)
    print("Test results:", stats)
    return stats


# Example entry point (for local testing)
if __name__ == "__main__":
    TEAM_A = """Garchomp @ Rocky Helmet
Ability: Rough Skin
- Earthquake
- Dragon Tail
- Fire Blast
- Stealth Rock
"""
    TEAM_B = """Gliscor @ Toxic Orb
Ability: Poison Heal
- Substitute
- Protect
- Earthquake
- Double Team
"""
    asyncio.run(test_ai(TEAM_A, TEAM_B))
