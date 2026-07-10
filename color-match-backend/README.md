# ColorMatch Backend

Backend en tiempo real para un juego de cartas multijugador por turnos (similar a UNO), construido con **FastAPI** y **WebSockets**.

Este proyecto es una evolución del trabajo original con **Tipos de Datos Abstractos (TDAs)** implementados como estructuras enlazadas manualmente (colas circulares, pilas, colas lineales). El código original se encuentra en:

- **Repositorio original:** [Uno-Colas / proyecto_colas](https://github.com/Richard0309/Uno-Colas-/tree/main/proyecto_colas)

Allí se implementaron los TDAS en Python base. Este backend los integra en un servidor web con WebSockets para partidas multiplayer en tiempo real.

---

## Arquitectura

```
color-match-backend/
├── requirements.txt                # Dependencias del proyecto
├── app/
│   ├── main.py                     # Punto de entrada FastAPI
│   ├── core/
│   │   └── config.py               # Configuración (pendiente)
│   ├── api/
│   │   ├── routes_ws.py            # Endpoint WebSocket (/ws/room/{id}/{player})
│   │   ├── routes_http.py          # Rutas HTTP (pendiente)
│   │   └── dependencies.py         # Dependencias FastAPI (pendiente)
│   ├── game/
│   │   ├── __init__.py             # Re-exports del paquete game
│   │   ├── circular_queue.py       # Cola circular (doblemente enlazada)
│   │   ├── linear_queue.py         # Cola lineal (FIFO)
│   │   ├── stack.py                # Pila (LIFO)
│   │   ├── models_tda.py           # Modelos de datos (pendiente)
│   │   ├── deck_generator.py       # Generación aleatoria de cartas
│   │   ├── card_logic.py           # Validación de jugadas
│   │   ├── engine.py               # Motor del juego (Game)
│   │   └── state.py                # Gestión global de partidas activas
│   ├── services/
│   │   └── supabase_client.py      # Cliente Supabase (pendiente)
│   └── websockets/
│       └── connection_manager.py   # Gestor de conexiones WebSocket
└── tests/
    ├── test_card_logic.py          # Tests de lógica de cartas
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

- **`LinearQueue`** — Lista simplemente enlazada (FIFO). Usada como:
  - Mazo de robo (`draw_pile`) del que los jugadores robán cartas.

---

## Requisitos

- Python 3.10+
- [FastAPI](https://fastapi.tiangolo.com/)
- [Uvicorn](https://www.uvicorn.org/)
- [pytest](https://docs.pytest.org/)
- [httpx2](https://pypi.org/project/httpx2/) (para TestClient)

Instalación:

```bash
pip install -r requirements.txt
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

Actualmente **60 tests** distribuidos en 4 archivos:

| Archivo | Tests | Cobertura |
|---|---|---|
| `tests/test_card_logic.py` | 25 | `insert_card`, `find_card`, `remove_played_card`, `is_card_playable` (exacto, comodín, mismo valor, mismo color, incompatible), `is_draw_two`, `is_skip`, `is_wild_draw_four`, `is_wild`, `is_direction_reversed` |
| `tests/test_tdas.py` | 3 | `CircularQueue` (enqueue, rotación), `Stack` (push/pop/peek) |
| `tests/test_engine.py` | 24 | `add_player` (máximo, partida activa), `start_game` (éxito, sin jugadores), `rotate_turn` (normal, reversa), `draw_card` (válido, no turno, inactivo), `play_card` (válido, no turno, inactivo, no en mano, incompatible, reverse, skip, comodín, victoria, +2, +4, +4 con cambio de color, +2 en reversa, draw pile vacío), `get_state` |
| `tests/test_websockets.py` | 6 | Conexión y broadcast, sala llena, juego empezado rechaza, play/draw card vía WebSocket, desconexión |

---

## Protocolo WebSocket

Conectar a: `/ws/room/{room_id}/{player_name}`

### Cliente → Servidor

| Acción | Payload |
|---|---|---|
| Iniciar partida | `{"action": "start_game"}` |
| Jugar carta | `{"action": "play_card", "card_id": "03 rojo"}` |
| Robar carta | `{"action": "draw_card"}` |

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
- [x] Motor de juego completo (inicio, turnos, validación, robo, +2, +4, reverse, skip, comodín con cambio de color, victoria)
- [x] Remover carta de la mano al jugarla
- [x] Mazo de robo (draw pile) con generación dinámica
- [x] Efectos especiales: +2, +4, reverse, skip, comodín con cambio de color
- [x] WebSockets con broadcast en tiempo real (con soporte `skip` para excluir al emisor)
- [x] Gestión global de partidas activas (`state.py` con `get_game`, `create_game`, `delete_game`)
- [x] Suite de tests (60 tests)
- [ ] Persistencia con Supabase
- [ ] Rutas HTTP REST
- [ ] Autenticación
