import random
from state import create_initial_state
from agent import game_agent
from tools import validate_move, resolve_round, update_game_state
def bot_choose_move(state):
    moves = ["rock", "paper", "scissors"]
    if not state["bot_bomb_used"]:
        moves.append("bomb")
    return random.choice(moves)
def explain_rules():
    print("""
Rock–Paper–Scissors–Plus (Best of 3)
• Moves: rock, paper, scissors, bomb (once)
• Bomb beats all; bomb vs bomb is draw
• Invalid input wastes the round
• Game ends after 3 rounds
""")
def run_game():
    explain_rules()
    state = create_initial_state()

    while state["round"] <= state["max_rounds"]:
        print(f"\nRound {state['round']}")
        user_move = input("Your move: ").lower().strip()

        validation = validate_move(user_move, state["user_bomb_used"])

        if not validation["valid"]:
            print(f"Invalid move: {validation['reason']}. Round wasted.")
            state["round"] += 1
            continue

        bot_move = bot_choose_move(state)
        result = resolve_round(user_move, bot_move)

        state = update_game_state(state, result, user_move, bot_move)

        print(f"You played: {user_move}")
        print(f"Bot played: {bot_move}")
        print(f"Round result: {result}")

    print("\nFinal Result")
    print(f"You: {state['user_score']} | Bot: {state['bot_score']}")

    if state["user_score"] > state["bot_score"]:
        print("You win!")
    elif state["bot_score"] > state["user_score"]:
        print("Bot wins!")
    else:
        print("Draw!")
if __name__ == "__main__":
    run_game()
