import random

# DEfine colors and forms
COLORS = ["rojo", "azul", "verde", "amarillo"]
ACCESSIBILITY_SHAPES = {
    "rojo": "triangulo",
    "azul": "circulo",
    "verde": "cuadrado",
    "amarillo": "estrella",
    "negro": "infinito" # For especial comodines
}

def generate_random_card() -> dict:
    """
    Genererate random cart bassed in legacy form, but transformed in web format(JSON)
    """
    valor_num = random.randint(1, 15)
    
    # Asignación de valores especiales
    if valor_num == 11:
        tipo = "+2"
    elif valor_num == 12:
        tipo = "+4"
    elif valor_num == 13:
        tipo = "cd" # Cambia dirección
    elif valor_num == 14:
        tipo = "ct" # Cambia turno / Salta
    elif valor_num == 15:
        tipo = "cc" # Cambia color
    else:
        # Normalization of numbers < 10 example : 3 == 03
        tipo = f"0{valor_num}" if valor_num < 10 else str(valor_num)

    # COlor asignation
    if tipo in ["+4", "cc"]:
        color = "negro"
    else:
        color = random.choice(COLORS)

    # 
    id_string = f"{tipo} {color}"

    return {
        "id": id_string,               # Ej: "03 rojo" (usado por card_logic.py)
        "value": tipo,                 # Ej: "03", "+2", "cd"
        "color": color,                # Ej: "rojo"
        "shape": ACCESSIBILITY_SHAPES[color] # Ej: "triangulo" (para UI accesible)
    }

def get_initial_top_card() -> dict:
    """
    Asegura que la primera carta en la mesa sea un número (no un comodín),
    para evitar conflictos lógicos al inicio de la partida.
    """
    while True:
        card = generate_random_card()
        # Verificamos si es un número (longitud 2 y empieza con dígito)
        if len(card["value"]) == 2 and card["value"][0].isdigit():
            return card