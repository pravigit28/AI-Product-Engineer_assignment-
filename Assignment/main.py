"""Main entry point for Rock-Paper-Scissors-Plus Game Referee."""

from rps_plus_referee import referee_agent, game_state, ADK_AVAILABLE
from game_logic import validate_move, resolve_round, update_game_state, get_bot_move


def explain_rules():
    """Explain game rules in ≤ 5 lines."""
    print("=" * 60)
    print("Rock-Paper-Scissors-Plus - Best of 3 rounds")
    print("Valid moves: rock, paper, scissors, bomb (once per game)")
    print("Bomb beats all other moves. Bomb vs bomb = draw")
    print("Invalid input wastes the round. Game ends after 3 rounds.")
    print("=" * 60)


def format_round_result(round_data: dict) -> str:
    """Format round result for display."""
    round_num = round_data["round_number"]
    user_move = round_data["user_move"]
    bot_move = round_data["bot_move"]
    winner = round_data["winner"]
    
    result_lines = [
        f"\n--- Round {round_num} ---",
        f"You played: {user_move}",
        f"Bot played: {bot_move}",
    ]
    
    if winner == "draw":
        result_lines.append("Result: Draw!")
    elif winner == "user":
        result_lines.append("Result: You win this round!")
    else:
        result_lines.append("Result: Bot wins this round!")
    
    result_lines.append(f"Score - You: {round_data['user_score']}, Bot: {round_data['bot_score']}")
    
    return "\n".join(result_lines)


def format_final_result() -> str:
    """Format final game result."""
    final_result = game_state.get_final_result()
    
    result_lines = [
        "\n" + "=" * 60,
        "GAME OVER",
        "=" * 60,
        f"Final Score - You: {game_state.user_score}, Bot: {game_state.bot_score}",
    ]
    
    if final_result == "user_wins":
        result_lines.append("🎉 Congratulations! You won the game!")
    elif final_result == "bot_wins":
        result_lines.append("🤖 Bot wins the game. Better luck next time!")
    else:
        result_lines.append("🤝 It's a draw!")
    
    result_lines.append("=" * 60)
    
    return "\n".join(result_lines)


def process_user_input(user_input: str) -> str:
    """
    Process user input using agent tools.
    
    This function demonstrates the separation of concerns:
    - Intent understanding: Parse user input
    - Game logic: Use tools to validate and resolve
    - Response generation: Format and return response
    """
    # Intent understanding: Normalize input
    user_input = user_input.strip().lower()
    
    # Check if game is already over
    if game_state.is_game_complete():
        return "Game is already complete. Please start a new game."
    
    # Use tool to validate move
    validation_result = referee_agent.tools["validate_move"].function(user_input)
    
    if not validation_result["is_valid"]:
        # Invalid move - waste the round
        game_state.round_count += 1
        response = f"⚠️  {validation_result['message']}"
        response += f"\nThis round is wasted. Round {game_state.round_count} of 3 completed."
        
        if game_state.is_game_complete():
            response += "\n" + format_final_result()
        else:
            response += f"\nRounds remaining: {3 - game_state.round_count}"
        
        return response
    
    # Valid move - resolve round using tool
    round_result = referee_agent.tools["resolve_round"].function(validation_result["move"])
    
    if "error" in round_result:
        return round_result["error"]
    
    # Format response
    response = format_round_result(round_result)
    
    # Check if game is complete
    if round_result["game_over"]:
        response += "\n" + format_final_result()
    else:
        rounds_remaining = 3 - game_state.round_count
        response += f"\n\nRounds remaining: {rounds_remaining}"
    
    return response


def main():
    """Main game loop."""
    explain_rules()
    
    print("\nLet's begin! Enter your moves when prompted.\n")
    
    # Game loop
    while not game_state.is_game_complete():
        try:
            user_input = input(f"Round {game_state.round_count + 1} - Enter your move: ").strip()
            
            if not user_input:
                print("Please enter a move.")
                continue
            
            response = process_user_input(user_input)
            print(response)
            print()  # Blank line for readability
            
        except KeyboardInterrupt:
            print("\n\nGame interrupted. Thanks for playing!")
            return
        except Exception as e:
            print(f"An error occurred: {e}")
            print("Please try again.")
    
    # Game is complete
    print("\nThanks for playing!")


if __name__ == "__main__":
    main()

