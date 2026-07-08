from typing import Dict, List, Optional
from app.game import CircularQueue
from app.game import LinearQueue
from app.game import Stack
import app.game as logic
# Here add  deck_generator.py
from app.game import generate_random_card, get_initial_top_card
class Game:
    def __init__(self, room_id: str):
        self.room_id = room_id
        self.is_active = False
        self.winner: Optional[str] = None
        
        # Init TDAS
        self.players = CircularQueue()       # Circular Queue for turns of platers
        self.discard_pile = Stack()          # Stack for carts of table
        
        #Diccionary with name of platers
        self.player_hands: Dict[str, CircularQueue] = {} 
        
        # Control variables
        self.reverse_count = 0               # Counting of direction change
        self.min_players = 2
        self.max_players = 4

    def add_player(self, player_name: str) -> bool:
        """Addd a player in the room"""
        if self.is_active:
            return False
            
        # Counting of total players
        current_players = len(self.players.to_list())
        if current_players >= self.max_players:
            return False
            
        self.players.enqueue_rear(player_name)
        self.player_hands[player_name] = CircularQueue()
        return True

    def start_game(self) -> bool:
        """Init game, repart decks and put first card on the table"""
        current_players = len(self.players.to_list())
        if current_players < self.min_players:
            return False
            
        self.is_active = True
        
        #Initial decks of 5 cards for everey player usign TDA
        for player in self.players.to_list():
            for _ in range(5):
                # Generate new card and extracting data for insert in TDA
                # Save string example "03 rojo" for performance and optimization
                new_card = generate_random_card()["id"]
                self.player_hands[player].enqueue_rear(new_card)
        
        # Put card on descarted deck
        carta_inicial = get_initial_top_card()["id"]
        self.discard_pile.push(carta_inicial)
        return True

    def rotate_turn(self):
        """Depending of direction, is turn of next plater(reverse/normal)"""
        if logic.is_direction_reversed(self.reverse_count):
            #reverse
            player = self.players.dequeue_rear()
            self.players.enqueue_front(player)
        else:
            # normal
            player = self.players.dequeue_front()
            self.players.enqueue_rear(player)

    def play_card(self, player_name: str, card_to_play: str, new_color: str = None) -> dict:
        """Normal logic when a pleyer put a card"""
        if not self.is_active or self.winner:
            return {"error": "El juego no está activo."}
            
        current_turn = self.players.peek_front()
        if player_name != current_turn:
            return {"error": "No es tu turno."}
            
        hand = self.player_hands[player_name]
        top_card = self.discard_pile.peek()
        
        # Card validation in hand
        found_card = logic.find_card(hand, card_to_play)
        if not found_card:
            return {"error": "La carta no existe en tu baraja."}
            
        # Compatibility validation
        if not logic.is_card_playable(card_to_play, top_card):
            return {"error": "Carta no compatible."}
            
        # Delete of the deck and put on the desk
        # (Aquí requeriremos una función extra en tu TDA para quitar una carta específica, 
        # o rotar hasta ella y hacer dequeue. Por ahora asumimos que se quita).
        self.discard_pile.push(card_to_play)
        
        # Win condition
        if hand.is_empty():
            self.winner = player_name
            self.is_active = False
            return self.get_state()
            
        # Comodines(+2, +4, saltos, reverse)
        # Integration of  logic.is_draw_two, logic.is_skip, etc.
        if logic.is_direction_reversed(1) if "cd" in card_to_play else False:
            self.reverse_count += 1
            
        # 6. Rotar turno
        self.rotate_turn()
        
        return self.get_state()

    def get_state(self) -> dict:
        """Full state of the game in JSON format."""
        return {
            "room_id": self.room_id,
            "is_active": self.is_active,
            "winner": self.winner,
            "current_turn": self.players.peek_front(),
            "top_card": self.discard_pile.peek(),
            "direction_reversed": logic.is_direction_reversed(self.reverse_count),
            "players_list": self.players.to_list(),
            "hands_count": {p: len(self.player_hands[p].to_list()) for p in self.player_hands}
        }