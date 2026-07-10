from app.game.engine import Game

def test_game_initialization():
    juego = Game("sala-test-1")
    
    # Probamos agregar jugadores
    assert juego.add_player("Carlos") == True
    assert juego.add_player("Ana") == True
    assert juego.add_player("Juan") == True
    
    # Verificamos estado inicial
    estado = juego.get_state()
    assert estado["is_active"] == False
    assert len(estado["players_list"]) == 3

def test_start_game_deals_cards():
    juego = Game("sala-test-2")
    juego.add_player("Carlos")
    juego.add_player("Ana")
    
    exito = juego.start_game()
    
    assert exito == True
    assert juego.is_active == True
    
    estado = juego.get_state()
    # Cada jugador debería tener 5 cartas iniciales
    assert estado["hands_count"]["Carlos"] == 5
    assert estado["hands_count"]["Ana"] == 5
    # Debería haber una carta en la mesa
    assert estado["top_card"] is not None