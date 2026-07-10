from fastapi.testclient import TestClient
from app.main import app
from app.api.routes_ws import active_games

client = TestClient(app)

def setup_function():
    active_games.clear()

def test_websocket_player_joined_broadcast():
    with client.websocket_connect("/ws/room/sala-123/Carlos") as ws_carlos:
        with client.websocket_connect("/ws/room/sala-123/Ana") as ws_ana:
            data_carlos = ws_carlos.receive_json()
            assert data_carlos["event"] == "player_joined"
            assert data_carlos["player"] == "Ana"

            ws_ana.send_json({"action": "start_game"})
            r_ana = ws_ana.receive_json()
            r_carlos = ws_carlos.receive_json()
            assert r_ana["event"] == "game_started"
            assert r_carlos["event"] == "game_started"

def test_websocket_room_full_rejected():
    with client.websocket_connect("/ws/room/llena/A") as ws_a:
        with client.websocket_connect("/ws/room/llena/B") as ws_b:
            with client.websocket_connect("/ws/room/llena/C") as ws_c:
                with client.websocket_connect("/ws/room/llena/D") as ws_d:
                    with client.websocket_connect("/ws/room/llena/E") as ws_e:
                        data = ws_e.receive_json()
                        assert "error" in data

def test_websocket_game_started_rejects_new_players():
    with client.websocket_connect("/ws/room/empezada/A") as ws_a:
        with client.websocket_connect("/ws/room/empezada/B") as ws_b:
            ws_b.send_json({"action": "start_game"})
            ws_a.receive_json()
            ws_b.receive_json()
            ws_a.receive_json()
            with client.websocket_connect("/ws/room/empezada/C") as ws_c:
                data = ws_c.receive_json()
                assert "error" in data

def test_websocket_play_card():
    import pytest
    with client.websocket_connect("/ws/room/pcard/A") as ws_a:
        with client.websocket_connect("/ws/room/pcard/B") as ws_b:
            ws_b.send_json({"action": "start_game"})
            ws_a.receive_json()
            r = ws_b.receive_json()
            assert r["event"] == "game_started"
            ws_a.receive_json()
            game = active_games.get("pcard")
            top_card = game.discard_pile.peek()
            hand = game.player_hands["A"]
            from app.game.card_logic import is_card_playable
            for c in hand.to_list():
                if is_card_playable(c, top_card):
                    ws_a.send_json({"action": "play_card", "card_id": c})
                    r = ws_a.receive_json()
                    assert r["event"] == "state_update"
                    break
            else:
                pytest.skip("No playable card in hand")
            ws_b.receive_json()

def test_websocket_draw_card():
    with client.websocket_connect("/ws/room/draw/A") as ws_a:
        with client.websocket_connect("/ws/room/draw/B") as ws_b:
            ws_b.send_json({"action": "start_game"})
            ws_a.receive_json()
            ws_b.receive_json()
            ws_a.receive_json()
            ws_a.send_json({"action": "draw_card"})
            r = ws_a.receive_json()
            assert r["event"] == "state_update"

def test_websocket_player_disconnect_broadcast():
    with client.websocket_connect("/ws/room/disco/A") as ws_a:
        with client.websocket_connect("/ws/room/disco/B") as ws_b:
            ws_a.close()
            data_b = ws_b.receive_json()
            assert data_b["event"] == "player_disconnected"
