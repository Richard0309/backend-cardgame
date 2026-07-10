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
        
        # --- Deck for take carts ---
        self.draw_pile = LinearQueue()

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


    # --- Draw carts ---
    def draw_card(self, player_name: str) -> dict:
        """A player cant draw carts"""
        if not self.is_active or self.winner:
            return {"error": "El juego no está activo."}
            
        current_turn = self.players.peek_front()
        if player_name != current_turn:
            return {"error": "No es tu turno."}
            
        # VERIFY is central deck is empty
        if self.draw_pile.is_empty():
            nueva_carta = generate_random_card()["id"]
            self.draw_pile.enqueue(nueva_carta)
            
        # DRAW for central queue
        drawn_card = self.draw_pile.dequeue()
        
        # Insert in to the deck of player that draw
        logic.insert_card(self.player_hands[player_name], drawn_card)
        
        
        self.rotate_turn()
        
        return self.get_state()

    def play_card(self, player_name: str, card_to_play: str, new_color: str = None) -> dict:
        if not self.is_active or self.winner:
            return {"error": "El juego no está activo."}

        current_turn = self.players.peek_front()
        if player_name != current_turn:
            return {"error": "No es tu turno."}

        hand = self.player_hands[player_name]
        top_card = self.discard_pile.peek()

        if not logic.remove_played_card(hand, card_to_play):
            return {"error": "La carta no existe en tu baraja."}

        if not logic.is_card_playable(card_to_play, top_card):
            logic.insert_card(hand, card_to_play)
            return {"error": "Carta no compatible con la mesa."}

        draw_count = 0
        if logic.is_draw_two(card_to_play):
            draw_count = 2
        elif logic.is_wild_draw_four(card_to_play):
            draw_count = 4

        if ("cc" in card_to_play or "+4" in card_to_play) and new_color:
            card_to_play = f"{card_to_play.split()[0]} {new_color}"

        self.discard_pile.push(card_to_play)

        if hand.is_empty():
            self.winner = player_name
            self.is_active = False
            return self.get_state()

        if "cd" in card_to_play:
            self.reverse_count += 1

        if draw_count > 0:
            self.rotate_turn()
            affected = self.players.peek_front()
            for _ in range(draw_count):
                if self.draw_pile.is_empty():
                    self.draw_pile.enqueue(generate_random_card()["id"])
                drawn = self.draw_pile.dequeue()
                logic.insert_card(self.player_hands[affected], drawn)

        if "ct" in card_to_play:
            self.rotate_turn()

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