from app.game.engine import Game

def test_game_initialization():
    juego = Game("sala-test-1")
    
    # try add players
    assert juego.add_player("Carlos") == True
    assert juego.add_player("Ana") == True
    assert juego.add_player("Juan") == True
    
    # Try initial state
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
    #Minimum of carts for player
    assert estado["hands_count"]["Carlos"] == 5
    assert estado["hands_count"]["Ana"] == 5
    # Minimum one cart on the desk
    assert estado["top_card"] is not None