from app.game.circular_queue import CircularQueue
from app.game.card_logic import (
    insert_card, insert_card_front, find_card, remove_played_card,
    is_card_playable, is_draw_two, is_skip,
    is_wild_draw_four, is_wild, is_direction_reversed,
)

def test_insert_card():
    deck = CircularQueue()
    insert_card(deck, "03 rojo")
    assert deck.to_list() == ["03 rojo"]

def test_insert_card_front():
    deck = CircularQueue()
    insert_card(deck, "03 rojo")
    insert_card_front(deck, "+2 verde")
    assert deck.to_list() == ["+2 verde", "03 rojo"]

def test_find_card_found():
    deck = CircularQueue()
    insert_card(deck, "03 rojo")
    insert_card(deck, "+2 verde")
    insert_card(deck, "05 azul")
    result = find_card(deck, "+2 verde")
    assert result == "+2 verde"
    assert deck.to_list() == ["+2 verde", "05 azul", "03 rojo"]

def test_find_card_not_found():
    deck = CircularQueue()
    insert_card(deck, "03 rojo")
    result = find_card(deck, "99 morado")
    assert result is None
    assert deck.to_list() == ["03 rojo"]

def test_find_card_empty():
    deck = CircularQueue()
    result = find_card(deck, "03 rojo")
    assert result is None

def test_remove_played_card_removes_and_returns_true():
    deck = CircularQueue()
    insert_card(deck, "03 rojo")
    insert_card(deck, "+2 verde")
    assert remove_played_card(deck, "03 rojo") == True
    assert deck.to_list() == ["+2 verde"]

def test_remove_played_card_not_found():
    deck = CircularQueue()
    insert_card(deck, "03 rojo")
    assert remove_played_card(deck, "99 morado") == False
    assert deck.to_list() == ["03 rojo"]

def test_remove_played_card_empty():
    deck = CircularQueue()
    assert remove_played_card(deck, "03 rojo") == False

def test_is_card_playable_exact_match():
    assert is_card_playable("03 rojo", "03 rojo") == True

def test_is_card_playable_wild_draw_four():
    assert is_card_playable("+4 negro", "03 rojo") == True

def test_is_card_playable_wild():
    assert is_card_playable("cc negro", "05 azul") == True

def test_is_card_playable_same_value():
    assert is_card_playable("03 rojo", "03 azul") == True

def test_is_card_playable_same_color():
    assert is_card_playable("03 rojo", "+2 rojo") == True

def test_is_card_playable_no_match():
    assert is_card_playable("03 rojo", "05 azul") == False

def test_is_card_playable_invalid_format():
    assert is_card_playable("", "03 rojo") == False

def test_is_draw_two_true():
    for card in ["+2 azul", "+2 rojo", "+2 verde", "+2 amarillo"]:
        assert is_draw_two(card) == True

def test_is_draw_two_false():
    assert is_draw_two("03 rojo") == False
    assert is_draw_two("+4 negro") == False

def test_is_skip_true():
    for card in ["ct azul", "ct rojo", "ct verde", "ct amarillo"]:
        assert is_skip(card) == True

def test_is_skip_false():
    assert is_skip("03 rojo") == False
    assert is_skip("cc negro") == False

def test_is_wild_draw_four_true():
    assert is_wild_draw_four("+4 negro") == True

def test_is_wild_draw_four_false():
    assert is_wild_draw_four("+2 rojo") == False
    assert is_wild_draw_four("cc negro") == False

def test_is_wild_true():
    assert is_wild("cc negro") == True

def test_is_wild_false():
    assert is_wild("03 rojo") == False
    assert is_wild("+4 negro") == False

def test_is_direction_reversed_even():
    assert is_direction_reversed(0) == False
    assert is_direction_reversed(2) == False

def test_is_direction_reversed_odd():
    assert is_direction_reversed(1) == True
    assert is_direction_reversed(3) == True
