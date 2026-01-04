"""Game state model for Rock-Paper-Scissors-Plus."""


class GameState:
    """Tracks game state including rounds, scores, and bomb usage."""
    
    def __init__(self):
        self.round_count = 0
        self.user_score = 0
        self.bot_score = 0
        self.user_bomb_used = False
        self.bot_bomb_used = False
        self.valid_moves = ['rock', 'paper', 'scissors', 'bomb']
        self.game_over = False
        self.current_round_user_move = None
        self.current_round_bot_move = None
        self.current_round_winner = None
    
    def reset_round(self):
        """Reset round-specific state."""
        self.current_round_user_move = None
        self.current_round_bot_move = None
        self.current_round_winner = None
    
    def is_game_complete(self):
        """Check if game has reached 3 rounds."""
        return self.round_count >= 3
    
    def get_final_result(self):
        """Get final game result."""
        if self.user_score > self.bot_score:
            return "user_wins"
        elif self.bot_score > self.user_score:
            return "bot_wins"
        else:
            return "draw"

