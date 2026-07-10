from app.game.circular_queue import CircularQueue
from app.game.stack import Stack

def test_circular_queue_enqueue_and_to_list():
    # 1. Preparación (Arrange)
    cola = CircularQueue()
    
    # 2. Acción (Act)
    cola.enqueue_rear("03 rojo")
    cola.enqueue_rear("+2 verde")
    
    # 3. Verificación (Assert)
    assert not cola.is_empty()
    assert cola.to_list() == ["03 rojo", "+2 verde"]

def test_circular_queue_rotation():
    cola = CircularQueue()
    cola.enqueue_rear("A")
    cola.enqueue_rear("B")
    
    # Rotación en sentido horario (como cuando pasa el turno normal)
    dato = cola.dequeue_front()
    cola.enqueue_rear(dato)
    
    assert cola.peek_front() == "B"
    assert cola.to_list() == ["B", "A"]

def test_stack_logic():
    pila = Stack()
    pila.push("00 negro")
    pila.push("05 azul")
    
    assert pila.peek() == "05 azul"
    assert pila.pop() == "05 azul"
    assert pila.peek() == "00 negro"