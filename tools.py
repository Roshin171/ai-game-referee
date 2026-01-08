
def validate_move(move: str, bomb_used: bool) -> dict:
    """
    Validates whether a move is legal.
    """
    valid_moves = ["rock", "paper", "scissors", "bomb"]

    if move not in valid_moves:
        return {"valid": False, "reason": "Invalid move"}

    if move == "bomb" and bomb_used:
        return {"valid": False, "reason": "Bomb already used"}

    return {"valid": True}
def resolve_round(user_move: str, bot_move: str) -> str:
    """
    Resolves the winner of a round.
    """
    if user_move == bot_move:
        return "draw"

    if user_move == "bomb" and bot_move == "bomb":
        return "draw"

    if user_move == "bomb":
        return "user"

    if bot_move == "bomb":
        return "bot"

    wins = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }

    return "user" if wins[user_move] == bot_move else "bot"
def update_game_state(
    state: dict,
    result: str,
    user_move: str,
    bot_move: str
) -> dict:
    """
    Updates game state after a round.
    """
    if result == "user":
        state["user_score"] += 1
    elif result == "bot":
        state["bot_score"] += 1

    if user_move == "bomb":
        state["user_bomb_used"] = True
    if bot_move == "bomb":
        state["bot_bomb_used"] = True

    state["history"].append({
        "round": state["round"],
        "user_move": user_move,
        "bot_move": bot_move,
        "winner": result
    })

    state["round"] += 1
    return state
