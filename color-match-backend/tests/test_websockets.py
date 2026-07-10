from fastapi.testclient import TestClient
from app.main import app  # Asegúrate de importar tu app principal

client = TestClient(app)

def test_websocket_connection_and_broadcast():
    # Conection for first player
    with client.websocket_connect("/ws/room/sala-123/Carlos") as websocket_carlos:
        
        # Conection of 2nd player
        with client.websocket_connect("/ws/room/sala-123/Ana") as websocket_ana:
            
            #Alert try
            data_carlos = websocket_carlos.receive_json()
            
            assert data_carlos["event"] == "player_joined"
            assert data_carlos["player"] == "Ana"

            # Probamos enviar una acción desde el cliente (Ana inicia el juego)
            websocket_ana.send_json({"action": "start_game"})
            
            # Ambos deberían recibir el evento de juego iniciado
            respuesta_ana = websocket_ana.receive_json()
            respuesta_carlos = websocket_carlos.receive_json()
            
            assert respuesta_ana["event"] == "game_started"
            assert respuesta_carlos["event"] == "game_started"