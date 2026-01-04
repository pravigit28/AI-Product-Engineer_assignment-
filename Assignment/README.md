# Rock-Paper-Scissors-Plus Game Referee

A minimal AI Game Referee chatbot built with Python and Google ADK that manages a game of Rock-Paper-Scissors-Plus between a user and a bot.

## State Model

The game state is managed by the `GameState` class (`game_state.py`), which tracks:

- **Round tracking**: `round_count` (0-3)
- **Scoring**: `user_score` and `bot_score`
- **Bomb usage**: `user_bomb_used` and `bot_bomb_used` flags to enforce the "once per game" constraint
- **Game status**: `game_over` flag and helper methods (`is_game_complete()`, `get_final_result()`)

The state persists across turns as a module-level instance, ensuring continuity throughout the game session. This design separates state management from the prompt/LLM context, meeting the requirement that "game state must not live only in the prompt."

## Agent and Tool Design

### Agent Architecture

The `RPSPlusReferee` agent (`rps_plus_referee.py`) uses Google ADK's `Agent` class with four explicit tools:

1. **`validate_move`**: Validates user input against game rules
   - Checks move validity (rock, paper, scissors, bomb)
   - Enforces bomb usage constraint (once per player)
   - Returns validation result and error messages

2. **`resolve_round`**: Executes a complete round
   - Generates bot move (random, respecting bomb constraint)
   - Determines winner using game logic
   - Updates game state (scores, bomb usage, round count)
   - Returns round outcome details

3. **`update_game_state`**: Explicit state mutation tool
   - Provides programmatic access to current game state
   - Returns complete state snapshot
   - Demonstrates explicit state management outside the prompt

4. **`get_game_status`**: Read-only state access
   - Returns current scores, round count, and game status
   - Useful for status checks without mutation

### Separation of Concerns

The architecture cleanly separates three concerns:

- **Intent Understanding** (`main.py::process_user_input`): Parses and normalizes user input
- **Game Logic** (`game_logic.py`): Pure functions for validation, resolution, and state updates
- **Response Generation** (`main.py`): Formats output for user display

The agent tools bridge these layers, allowing the conversational interface to leverage game logic without tight coupling.

## Trade-offs

1. **Tool Granularity**: Tools are designed to be explicit and focused. `resolve_round` combines bot move generation, winner resolution, and state update for efficiency, but could be split into separate tools for even finer control.

2. **Fallback Implementation**: The code includes a fallback `SimpleAgent` class if Google ADK is not available. This ensures the game runs even without ADK installed, but may not fully demonstrate ADK capabilities.

3. **State Persistence**: Using a module-level `game_state` instance is simple and effective for a single-session game, but doesn't support multiple concurrent games. For production, a session management layer would be needed.

4. **Bot Strategy**: The bot uses random move selection. A more strategic bot (e.g., using game theory) would improve gameplay but wasn't required for this minimal implementation.

5. **Error Handling**: Invalid moves waste the round as specified, but the implementation could provide more nuanced feedback or recovery options.

## Improvements with More Time

1. **Enhanced ADK Integration**: Fully leverage ADK's structured outputs and agent orchestration features for more sophisticated intent understanding and response generation.

2. **Session Management**: Support multiple concurrent games with session IDs, enabling the referee to handle multiple players simultaneously.

3. **Advanced Bot AI**: Implement a strategic bot that adapts to player patterns, uses game theory, or learns from previous rounds.

4. **Input Parsing**: Add natural language understanding to accept moves in various formats (e.g., "I choose rock", "rock", "r").

5. **Game History**: Track and display move history, allowing players to review previous rounds.

6. **Configuration**: Make game parameters (round count, available moves) configurable rather than hardcoded.

7. **Testing**: Add comprehensive unit tests for game logic and integration tests for the full game flow.

8. **Logging**: Add structured logging for debugging and game analytics.

## Running the Game

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the game:
   ```bash
   python main.py
   ```

3. Follow the prompts to play. The game automatically ends after 3 rounds.

## File Structure

- `main.py`: CLI interface and game loop
- `game_state.py`: Game state model
- `game_logic.py`: Core game logic functions
- `rps_plus_referee.py`: ADK agent and tool definitions
- `requirements.txt`: Python dependencies

