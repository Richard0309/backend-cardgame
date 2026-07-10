# ColorMatch Backend

Backend en tiempo real para un juego de cartas multijugador por turnos (similar a UNO), construido con **FastAPI** y **WebSockets**.

Este proyecto es una evolución del trabajo original con **Tipos de Datos Abstractos (TDAs)** implementados como estructuras enlazadas manualmente (colas circulares, pilas, colas lineales). El código original se encuentra en:

- **Repositorio original:** [Uno-Colas / proyecto_colas](https://github.com/Richard0309/Uno-Colas-/tree/main/proyecto_colas)

Allí se implementaron los TDAS en Python base. Este backend los integra en un servidor web con WebSockets para partidas multiplayer en tiempo real.

---

## Arquitectura

```
color-match-backend/
├── app/
│   ├── main.py                     # Punto de entrada FastAPI
│   ├── api/
│   │   └── routes_ws.py            # Endpoint WebSocket (/ws/room/{id}/{player})
│   ├── game/
│   │   ├── circular_queue.py       # Cola circular (doblemente enlazada)
│   │   ├── linear_queue.py         # Cola lineal (FIFO)
│   │   ├── stack.py                # Pila (LIFO)
│   │   ├── deck_generator.py       # Generación aleatoria de cartas
│   │   ├── card_logic.py           # Validación de jugadas
│   │   └── engine.py               # Motor del juego (Game)
│   └── websockets/
│       └── connection_manager.py   # Gestor de conexiones WebSocket
└── tests/
    ├── test_tdas.py                # Tests de estructuras
    ├── test_engine.py              # Tests del motor
    └── test_websockets.py          # Tests WebSocket
```

### TDAs (Tipos de Datos Abstractos)

Las estructuras están implementadas desde cero con nodos enlazados, sin depender de `collections.deque` ni librerías externas:

- **`CircularQueue`** — Lista doblemente enlazada circular. Usada para:
  - Turnos de jugadores (rotación adelante/atrás según dirección).
  - Manos de cada jugador (conjunto de cartas).

- **`Stack`** — Lista simplemente enlazada (LIFO). Usada para:
  - Pila de descarte (cartas jugadas en la mesa).

- **`LinearQueue`** — Lista simplemente enlazada (FIFO). Definida pero aún no integrada (prevista para mazo de robo).

---

## Requisitos

- Python 3.10+
- [FastAPI](https://fastapi.tiangolo.com/)
- [Uvicorn](https://www.uvicorn.org/)
- [pytest](https://docs.pytest.org/)

Instalación:

```bash
pip install fastapi uvicorn pytest websockets
```

---

## Ejecución

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

El servidor iniciará en `http://localhost:8000`.

---

## Tests

```bash
pytest tests/ -v
```

Actualmente **6 tests** que cubren: TDAs (cola circular, pila), motor del juego (inicialización, reparto de cartas), y conexión WebSocket (join y broadcast).

---

## Protocolo WebSocket

Conectar a: `/ws/room/{room_id}/{player_name}`

### Cliente → Servidor

| Acción | Payload |
|---|---|
| Iniciar partida | `{"action": "start_game"}` |
| Jugar carta | `{"action": "play_card", "card_id": "03 rojo"}` |

### Servidor → Cliente

| Evento | Descripción |
|---|---|
| `player_joined` | Un jugador se unió a la sala |
| `game_started` | La partida comenzó (incluye `state`) |
| `state_update` | Actualización del estado tras una jugada |
| `player_disconnected` | Un jugador se desconectó |
| `error` | Error (sala llena, no es tu turno, carta inválida) |

### Formato de carta

Cada carta se representa como `"{tipo} {color}"`. Ejemplos:

| ID | Significado |
|---|---|
| `03 rojo` | Número 3 rojo |
| `10 azul` | Número 10 azul |
| `+2 verde` | Toma 2 verde |
| `+4 negro` | Comodín toma 4 |
| `cd amarillo` | Cambia dirección |
| `ct rojo` | Salta turno |
| `cc negro` | Comodín cambia color |

---

## Estado del proyecto

- [x] TDAs funcionales (CircularQueue, Stack, LinearQueue)
- [x] Motor de juego básico (inicio, turnos, validación)
- [x] WebSockets con broadcast en tiempo real
- [ ] Remover carta de la mano al jugarla
- [ ] Mazo de robo (draw pile)
- [ ] Efectos especiales (+2, salto, +4, cambio de color)
- [ ] Persistencia con Supabase
- [ ] Rutas HTTP REST
- [ ] Autenticación
