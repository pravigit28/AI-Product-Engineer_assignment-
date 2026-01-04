"""Rock-Paper-Scissors-Plus Game Referee using Google ADK."""

from typing import Dict, Any
from game_state import GameState
from game_logic import validate_move, resolve_round, update_game_state, get_bot_move


# Initialize game state (persists across turns)
game_state = GameState()


def validate_user_move(move: str) -> Dict[str, Any]:
    """
    Tool: Validate a user's move.
    
    Args:
        move: The move to validate
    
    Returns:
        Dictionary with validation result and message
    """
    is_valid, message = validate_move(move, game_state, is_user=True)
    return {
        "is_valid": is_valid,
        "message": message,
        "move": move.lower().strip() if is_valid else None
    }


def resolve_round_outcome(user_move: str) -> Dict[str, Any]:
    """
    Tool: Resolve a round by getting bot move and determining winner.
    
    Args:
        user_move: User's validated move
    
    Returns:
        Dictionary with round outcome details
    """
    if game_state.is_game_complete():
        return {
            "error": "Game is already complete. Cannot play more rounds.",
            "round_count": game_state.round_count
        }
    
    # Get bot move
    bot_move = get_bot_move(game_state)
    
    # Resolve winner
    winner = resolve_round(user_move, bot_move)
    
    # Update game state
    update_game_state(winner, user_move, bot_move, game_state)
    
    return {
        "round_number": game_state.round_count,
        "user_move": user_move,
        "bot_move": bot_move,
        "winner": winner,
        "user_score": game_state.user_score,
        "bot_score": game_state.bot_score,
        "game_over": game_state.game_over
    }


def update_game_state_tool(round_data: Dict[str, Any] = None) -> Dict[str, Any]:
    """
    Tool: Update game state (explicit tool for state mutation).
    
    Args:
        round_data: Optional round outcome data (for explicit state updates)
    
    Returns:
        Updated game state summary
    """
    return {
        "round_count": game_state.round_count,
        "user_score": game_state.user_score,
        "bot_score": game_state.bot_score,
        "user_bomb_used": game_state.user_bomb_used,
        "bot_bomb_used": game_state.bot_bomb_used,
        "game_over": game_state.game_over
    }


def get_game_status() -> Dict[str, Any]:
    """
    Tool: Get current game status.
    
    Returns:
        Current game state information
    """
    return {
        "round_count": game_state.round_count,
        "user_score": game_state.user_score,
        "bot_score": game_state.bot_score,
        "user_bomb_used": game_state.user_bomb_used,
        "bot_bomb_used": game_state.bot_bomb_used,
        "game_over": game_state.game_over,
        "rounds_remaining": max(0, 3 - game_state.round_count)
    }


# Try to import Google ADK, fallback to simple implementation if not available
try:
    from google.adk.agents import Agent
    from google.adk.tools import Tool
    
    # Define tools
    validate_move_tool = Tool(
        name="validate_move",
        description="Validates a user's move. Checks if move is valid and if bomb can be used.",
        function=validate_user_move
    )
    
    resolve_round_tool = Tool(
        name="resolve_round",
        description="Resolves a round by getting bot move, determining winner, and updating scores.",
        function=resolve_round_outcome
    )
    
    update_state_tool = Tool(
        name="update_game_state",
        description="Updates and returns the current game state after a round.",
        function=update_game_state_tool
    )
    
    get_status_tool = Tool(
        name="get_game_status",
        description="Gets the current game status including scores and round count.",
        function=get_game_status
    )
    
    # Create agent
    referee_agent = Agent(
        name="RPSPlusReferee",
        description="A referee agent for Rock-Paper-Scissors-Plus game",
        tools=[validate_move_tool, resolve_round_tool, update_state_tool, get_status_tool]
    )
    
    ADK_AVAILABLE = True
    
except ImportError:
    # Fallback: Simple tool registry if ADK not available
    print("Warning: Google ADK not found. Using fallback implementation.")
    ADK_AVAILABLE = False
    
    class SimpleTool:
        def __init__(self, name, description, function):
            self.name = name
            self.description = description
            self.function = function
    
    class SimpleAgent:
        def __init__(self, name, description, tools):
            self.name = name
            self.description = description
            self.tools = {tool.name: tool for tool in tools}
    
    validate_move_tool = SimpleTool("validate_move", "Validates a user's move", validate_user_move)
    resolve_round_tool = SimpleTool("resolve_round", "Resolves a round", resolve_round_outcome)
    update_state_tool = SimpleTool("update_game_state", "Updates game state", update_game_state_tool)
    get_status_tool = SimpleTool("get_game_status", "Gets game status", get_game_status)
    
    referee_agent = SimpleAgent(
        "RPSPlusReferee",
        "A referee agent for Rock-Paper-Scissors-Plus game",
        [validate_move_tool, resolve_round_tool, update_state_tool, get_status_tool]
    )

