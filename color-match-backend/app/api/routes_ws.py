from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.websockets.connection_manager import manager
from app.game.engine import Game
from typing import Dict

router = APIRouter()

# Global diccionary in memory for manage sessions
active_games: Dict[str, Game] = {}

@router.websocket("/ws/room/{room_id}/{player_name}")
async def websocket_endpoint(websocket: WebSocket, room_id: str, player_name: str):
    await manager.connect(websocket, room_id)
    
    # If room don't exists, create new
    if room_id not in active_games:
        active_games[room_id] = Game(room_id)
    
    game = active_games[room_id]
    
    # Try add the player
    if not game.add_player(player_name):
        await manager.send_personal_message({"error": "La sala está llena o el juego ya empezó."}, websocket)
        manager.disconnect(websocket, room_id)
        return

    # Notify to others that new player enter
    await manager.broadcast_to_room({
        "event": "player_joined",
        "player": player_name,
        "message": f"{player_name} se ha unido a la sala."
    }, room_id, skip=websocket)

    try:
        # Bucle to listen status game
        while True:
            # Esperamos que el frontend envíe un JSON
            data = await websocket.receive_json()
            action = data.get("action")

            if action == "start_game":
                success = game.start_game()
                if success:
                    await manager.broadcast_to_room({
                        "event": "game_started",
                        "state": game.get_state()
                    }, room_id)
                else:
                    await manager.send_personal_message({"error": "No hay suficientes jugadores."}, websocket)

            elif action == "play_card":
                card_id = data.get("card_id") # Ej: "03 rojo"
                
                # TDA and motor logic
                new_state_or_error = game.play_card(player_name, card_id)
                
                if "error" in new_state_or_error:
                    await manager.send_personal_message(new_state_or_error, websocket)
                else:
                    await manager.broadcast_to_room({
                        "event": "state_update",
                        "state": new_state_or_error
                    }, room_id)
            elif action =="draw_card":
                new_state_or_error=game.draw_card(player_name)
                if "error" in new_state_or_error:
                    await manager.send_personal_message(new_state_or_error, websocket)
                else:
                    await manager.broadcast_to_room({
                        "event": "state_update",
                        "state": new_state_or_error
                    }, room_id)



    except WebSocketDisconnect:
        manager.disconnect(websocket, room_id)
        await manager.broadcast_to_room({
            "event": "player_disconnected",
            "message": f"{player_name} ha abandonado la partida."
        }, room_id)
