from app.game.circular_queue import CircularQueue

# Functions for manipulation to cards
def insert_card(deck: CircularQueue, card: str):
    deck.enqueue_rear(card)

def insert_card_front(deck: CircularQueue, card: str):
    deck.enqueue_front(card)

def find_card(deck: CircularQueue, target_card: str) -> str | None:
    aux = CircularQueue()
    count = 0
    found_card = None
    
    while not deck.is_empty():
        aux.enqueue_rear(deck.dequeue_front())
        count += 1
        
    while not aux.is_empty():
        deck.enqueue_rear(aux.dequeue_front())
        
    rotations = 0
    while deck.peek_front() != target_card and rotations <= count:
        deck.enqueue_rear(deck.dequeue_front())
        rotations += 1
        
    if rotations <= count and deck.peek_front() == target_card:
        found_card = deck.peek_front()
        
    return found_card

def remove_played_card(deck: CircularQueue, target_card: str) -> bool:
    """
    Rota la cola circular hasta que la carta objetivo esté al frente,
    y luego usa dequeue_front() para eliminarla.
    """
    if deck.is_empty():
        return False

    count = len(deck.to_list())
    rotations = 0

    while deck.peek_front() != target_card and rotations < count:
        card = deck.dequeue_front()
        deck.enqueue_rear(card)
        rotations += 1

    if deck.peek_front() == target_card:
        deck.dequeue_front()
        return True

    return False

# Logic game
def is_card_playable(played_card: str, top_card: str) -> bool:
    if played_card == top_card or played_card == "+4 negro" or played_card == "cc negro":
        return True
        
    # Extract the number/type (positions 0 and 1) and the color (position 3)
    # Example: "03 red" -> card_val = "0", card_color = "r" (index 3)
    try:
        played_val = played_card[1]
        top_val = top_card[1]
        played_color_id = played_card[3] 
        top_color_id = top_card[3]
        
        return (played_val == top_val) or (played_color_id == top_color_id)
    except IndexError:
        return False

def is_draw_two(card: str) -> bool:
    return card in ["+2 azul", "+2 rojo", "+2 verde", "+2 amarillo"]

def is_skip(card: str) -> bool:
    return card in ["ct azul", "ct rojo", "ct verde", "ct amarillo"]

def is_wild_draw_four(card: str) -> bool:
    return card == "+4 negro"
    
def is_wild(card: str) -> bool:
    return card == "cc negro"
    
def is_direction_reversed(reverse_count: int) -> bool:
    #If counting reverse is odd, the direction is inverse
    return reverse_count % 2 != 0