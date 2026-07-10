from app.game.engine import Game

def make_ready_game() -> Game:
    juego = Game("test")
    juego.add_player("Carlos")
    juego.add_player("Ana")
    juego.start_game()
    return juego

def test_game_initialization():
    juego = Game("sala-test-1")

    assert juego.add_player("Carlos") == True
    assert juego.add_player("Ana") == True
    assert juego.add_player("Juan") == True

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
    assert estado["hands_count"]["Carlos"] == 5
    assert estado["hands_count"]["Ana"] == 5
    assert estado["top_card"] is not None

def test_add_player_max_players():
    juego = Game("test")
    assert juego.add_player("A") == True
    assert juego.add_player("B") == True
    assert juego.add_player("C") == True
    assert juego.add_player("D") == True
    assert juego.add_player("E") == False

def test_add_player_game_already_active():
    juego = Game("test")
    juego.add_player("A")
    juego.add_player("B")
    juego.start_game()
    assert juego.add_player("C") == False

def test_start_game_not_enough_players():
    juego = Game("test")
    assert juego.start_game() == False
    assert juego.is_active == False

def test_rotate_turn_normal():
    juego = Game("test")
    juego.add_player("A")
    juego.add_player("B")
    juego.add_player("C")
    assert juego.get_state()["current_turn"] == "A"
    juego.rotate_turn()
    assert juego.get_state()["current_turn"] == "B"
    juego.rotate_turn()
    assert juego.get_state()["current_turn"] == "C"

def test_rotate_turn_reversed():
    juego = Game("test")
    juego.add_player("A")
    juego.add_player("B")
    juego.add_player("C")
    juego.reverse_count = 1
    juego.rotate_turn()
    assert juego.get_state()["current_turn"] == "C"
    juego.rotate_turn()
    assert juego.get_state()["current_turn"] == "B"

def test_draw_card():
    juego = make_ready_game()
    initial_count = juego.get_state()["hands_count"]["Carlos"]
    result = juego.draw_card("Carlos")
    assert "error" not in result
    assert juego.get_state()["hands_count"]["Carlos"] == initial_count + 1

def test_draw_card_not_your_turn():
    juego = make_ready_game()
    result = juego.draw_card("Ana")
    assert "error" in result

def test_draw_card_game_inactive():
    juego = Game("test")
    juego.add_player("A")
    result = juego.draw_card("A")
    assert "error" in result

def test_play_card_valid():
    juego = make_ready_game()
    top_card = juego.get_state()["top_card"]
    hand = juego.player_hands["Carlos"]
    from app.game.card_logic import is_card_playable
    for c in hand.to_list():
        if is_card_playable(c, top_card):
            estado = juego.play_card("Carlos", c)
            assert "error" not in estado
            return
    assert False, "No playable card in hand"

def test_play_card_not_your_turn():
    juego = make_ready_game()
    result = juego.play_card("Ana", "03 rojo")
    assert "error" in result

def test_play_card_game_inactive():
    juego = Game("test")
    juego.add_player("A")
    result = juego.play_card("A", "03 rojo")
    assert "error" in result

def test_play_card_not_in_hand():
    juego = make_ready_game()
    result = juego.play_card("Carlos", "99 morado")
    assert "error" in result

def test_play_card_not_compatible():
    juego = make_ready_game()
    top_card = juego.get_state()["top_card"]
    top_val = top_card[0]
    incompatible = "99 morado"
    result = juego.play_card("Carlos", incompatible)
    assert "error" in result

def test_play_card_reverse():
    juego = make_ready_game()
    juego.player_hands["Carlos"] = type(juego.player_hands["Carlos"])()
    from app.game import insert_card
    insert_card(juego.player_hands["Carlos"], "cd rojo")
    insert_card(juego.player_hands["Carlos"], "05 rojo")
    juego.discard_pile = type(juego.discard_pile)()
    juego.discard_pile.push("03 rojo")
    estado = juego.play_card("Carlos", "cd rojo")
    assert "error" not in estado
    assert juego.reverse_count == 1

def test_play_card_skip():
    juego = make_ready_game()
    juego.player_hands["Carlos"] = type(juego.player_hands["Carlos"])()
    from app.game import insert_card
    insert_card(juego.player_hands["Carlos"], "ct rojo")
    juego.discard_pile = type(juego.discard_pile)()
    juego.discard_pile.push("03 rojo")
    estado = juego.play_card("Carlos", "ct rojo")
    assert "error" not in estado

def test_play_card_wild_with_color():
    juego = make_ready_game()
    juego.player_hands["Carlos"] = type(juego.player_hands["Carlos"])()
    from app.game import insert_card
    insert_card(juego.player_hands["Carlos"], "cc negro")
    juego.discard_pile = type(juego.discard_pile)()
    juego.discard_pile.push("05 azul")
    estado = juego.play_card("Carlos", "cc negro", "rojo")
    assert "error" not in estado
    assert "cc rojo" in juego.discard_pile.peek()

def test_play_card_win():
    juego = make_ready_game()
    juego.player_hands["Carlos"] = type(juego.player_hands["Carlos"])()
    from app.game import insert_card
    insert_card(juego.player_hands["Carlos"], "03 rojo")
    juego.discard_pile = type(juego.discard_pile)()
    juego.discard_pile.push("03 azul")
    estado = juego.play_card("Carlos", "03 rojo")
    assert estado.get("winner") == "Carlos"
    assert juego.is_active == False

def test_play_card_draw_two():
    juego = Game("test")
    juego.add_player("A")
    juego.add_player("B")
    juego.add_player("C")
    juego.start_game()
    from app.game.card_logic import insert_card
    juego.player_hands["A"] = type(juego.player_hands["A"])()
    insert_card(juego.player_hands["A"], "+2 verde")
    insert_card(juego.player_hands["A"], "05 verde")
    juego.discard_pile = type(juego.discard_pile)()
    juego.discard_pile.push("03 verde")
    initial_b = juego.get_state()["hands_count"]["B"]
    estado = juego.play_card("A", "+2 verde")
    assert "error" not in estado
    assert juego.get_state()["hands_count"]["B"] == initial_b + 2
    assert juego.get_state()["current_turn"] == "C"

def test_play_card_draw_two_skips_affected():
    juego = Game("test")
    juego.add_player("A")
    juego.add_player("B")
    juego.add_player("C")
    juego.start_game()
    from app.game.card_logic import insert_card
    juego.player_hands["A"] = type(juego.player_hands["A"])()
    insert_card(juego.player_hands["A"], "+2 rojo")
    insert_card(juego.player_hands["A"], "05 rojo")
    juego.discard_pile = type(juego.discard_pile)()
    juego.discard_pile.push("05 rojo")
    estado = juego.play_card("A", "+2 rojo")
    assert "error" not in estado
    assert juego.get_state()["current_turn"] == "C"

def test_play_card_draw_four():
    juego = Game("test")
    juego.add_player("A")
    juego.add_player("B")
    juego.add_player("C")
    juego.start_game()
    from app.game.card_logic import insert_card
    juego.player_hands["A"] = type(juego.player_hands["A"])()
    insert_card(juego.player_hands["A"], "+4 negro")
    insert_card(juego.player_hands["A"], "05 rojo")
    juego.discard_pile = type(juego.discard_pile)()
    juego.discard_pile.push("05 azul")
    initial_b = juego.get_state()["hands_count"]["B"]
    estado = juego.play_card("A", "+4 negro")
    assert "error" not in estado
    assert juego.get_state()["hands_count"]["B"] == initial_b + 4
    assert juego.get_state()["current_turn"] == "C"

def test_play_card_draw_four_with_color_change():
    juego = Game("test")
    juego.add_player("A")
    juego.add_player("B")
    juego.add_player("C")
    juego.start_game()
    from app.game.card_logic import insert_card
    juego.player_hands["A"] = type(juego.player_hands["A"])()
    insert_card(juego.player_hands["A"], "+4 negro")
    insert_card(juego.player_hands["A"], "05 rojo")
    juego.discard_pile = type(juego.discard_pile)()
    juego.discard_pile.push("05 azul")
    initial_b = juego.get_state()["hands_count"]["B"]
    estado = juego.play_card("A", "+4 negro", "rojo")
    assert "error" not in estado
    assert juego.get_state()["hands_count"]["B"] == initial_b + 4
    assert juego.get_state()["current_turn"] == "C"
    assert "+4 rojo" in juego.discard_pile.peek()

def test_play_card_draw_two_reversed_direction():
    juego = Game("test")
    juego.add_player("A")
    juego.add_player("B")
    juego.add_player("C")
    juego.start_game()
    from app.game.card_logic import insert_card
    juego.player_hands["A"] = type(juego.player_hands["A"])()
    insert_card(juego.player_hands["A"], "+2 verde")
    insert_card(juego.player_hands["A"], "05 verde")
    juego.discard_pile = type(juego.discard_pile)()
    juego.discard_pile.push("03 verde")
    juego.reverse_count = 1
    initial_c = juego.get_state()["hands_count"]["C"]
    estado = juego.play_card("A", "+2 verde")
    assert "error" not in estado
    assert juego.get_state()["hands_count"]["C"] == initial_c + 2
    assert juego.get_state()["current_turn"] == "B"

def test_play_card_draw_generates_cards_when_draw_pile_empty():
    juego = Game("test")
    juego.add_player("A")
    juego.add_player("B")
    juego.add_player("C")
    juego.start_game()
    from app.game.card_logic import insert_card
    juego.player_hands["A"] = type(juego.player_hands["A"])()
    insert_card(juego.player_hands["A"], "+2 verde")
    insert_card(juego.player_hands["A"], "05 verde")
    juego.discard_pile = type(juego.discard_pile)()
    juego.discard_pile.push("03 verde")
    juego.draw_pile.clear()
    initial_b = juego.get_state()["hands_count"]["B"]
    estado = juego.play_card("A", "+2 verde")
    assert "error" not in estado
    assert juego.get_state()["hands_count"]["B"] == initial_b + 2

def test_get_state_structure():
    juego = Game("test")
    juego.add_player("A")
    estado = juego.get_state()
    assert "room_id" in estado
    assert "is_active" in estado
    assert "winner" in estado
    assert "current_turn" in estado
    assert "top_card" in estado
    assert "direction_reversed" in estado
    assert "players_list" in estado
    assert "hands_count" in estado
