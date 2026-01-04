"""Game logic functions for Rock-Paper-Scissors-Plus."""

import random
from typing import Tuple
from game_state import GameState


def validate_move(move: str, game_state: GameState, is_user: bool = True) -> Tuple[bool, str]:
    """
    Validate a move.
    
    Args:
        move: The move to validate
        game_state: Current game state
        is_user: Whether this is a user move (True) or bot move (False)
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    move = move.lower().strip()
    
    if move not in game_state.valid_moves:
        return False, f"Invalid move '{move}'. Valid moves: rock, paper, scissors, bomb"
    
    if move == 'bomb':
        if is_user and game_state.user_bomb_used:
            return False, "You've already used your bomb this game. Choose another move."
        if not is_user and game_state.bot_bomb_used:
            return False, "Bot has already used its bomb."
    
    return True, ""


def resolve_round(user_move: str, bot_move: str) -> str:
    """
    Determine the winner of a round.
    
    Args:
        user_move: User's move
        bot_move: Bot's move
    
    Returns:
        'user', 'bot', or 'draw'
    """
    user_move = user_move.lower().strip()
    bot_move = bot_move.lower().strip()
    
    # Both bombs = draw
    if user_move == 'bomb' and bot_move == 'bomb':
        return 'draw'
    
    # Bomb beats everything else
    if user_move == 'bomb':
        return 'user'
    if bot_move == 'bomb':
        return 'bot'
    
    # Same move = draw
    if user_move == bot_move:
        return 'draw'
    
    # Standard RPS rules
    winning_combinations = {
        ('rock', 'scissors'),
        ('scissors', 'paper'),
        ('paper', 'rock')
    }
    
    if (user_move, bot_move) in winning_combinations:
        return 'user'
    else:
        return 'bot'


def update_game_state(winner: str, user_move: str, bot_move: str, game_state: GameState) -> None:
    """
    Update game state after a round.
    
    Args:
        winner: 'user', 'bot', or 'draw'
        user_move: User's move
        bot_move: Bot's move
        game_state: Game state to update
    """
    game_state.round_count += 1
    game_state.current_round_user_move = user_move
    game_state.current_round_bot_move = bot_move
    game_state.current_round_winner = winner
    
    if winner == 'user':
        game_state.user_score += 1
    elif winner == 'bot':
        game_state.bot_score += 1
    
    if user_move == 'bomb':
        game_state.user_bomb_used = True
    if bot_move == 'bomb':
        game_state.bot_bomb_used = True
    
    if game_state.is_game_complete():
        game_state.game_over = True


def get_bot_move(game_state: GameState) -> str:
    """
    Generate bot's move.
    
    Args:
        game_state: Current game state
    
    Returns:
        Bot's move
    """
    moves = ['rock', 'paper', 'scissors']
    if not game_state.bot_bomb_used:
        moves.append('bomb')
    return random.choice(moves)

