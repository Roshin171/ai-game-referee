from google.adk import Agent
from tools import validate_move, resolve_round, update_game_state

game_agent = Agent(
    name="game_referee",
    tools=[
        validate_move,
        resolve_round,
        update_game_state
    ]
)
