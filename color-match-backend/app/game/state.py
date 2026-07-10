from typing import Dict, Optional
from app.game.engine import Game

active_games: Dict[str, Game] = {}

def get_game(room_id: str) -> Optional[Game]:
    return active_games.get(room_id)

def create_game(room_id: str) -> Game:
    if room_id in active_games:
        return active_games[room_id]
    game = Game(room_id)
    active_games[room_id] = game
    return game

def delete_game(room_id: str) -> bool:
    if room_id in active_games:
        del active_games[room_id]
        return True
    return False
