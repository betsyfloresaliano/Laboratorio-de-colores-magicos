import datetime
import random
import sys
import time

combinaciones_magicas = {
    ("amarillo", "blanco"): "un color Creamy suave 🍦",
    ("blanco", "naranja"): "un color Naranja Claro 🍊",
    ("blanco", "rosado"): "un color Rosa Pastel 🌸",
    ("blanco", "rojo"): "un color Rosado 🏵️",
    ("blanco", "morado"): "un color Lavanda 💜",
    ("azul", "blanco"): "un color Celeste 🐳",
    ("blanco", "verde"): "un color Verde Claro 🌿",
    ("blanco", "marron"): "un color Beige 🐚",
    ("blanco", "negro"): "el color Gris 🐀",
    ("amarillo", "naranja"): "un color Amarillo Anaranjado ☀️",
    ("amarillo", "rosado"): "un color Salmón ✨",
    ("amarillo", "rojo"): "el color NARANJA 🍊",
    ("amarillo", "morado"): "un color Marrón Ocre 🍂",
    ("amarillo", "azul"): "el color VERDE 🍏",
    ("amarillo", "verde"): "un color Verde Limón 🍋",
    ("amarillo", "marron"): "un color Arena 🏖️",
    ("amarillo", "negro"): "un color Verde Oliva Oscuro 🌿",
    ("marron", "naranja"): "un color Terracota 🧱",
    ("negro", "naranja"): "un color Marrón Oscuro ☕",
    ("naranja", "rosado"): "un color Coral 🦩",
    ("naranja", "rojo"): "un color Rojo Anaranjado 🔥",
    ("naranja", "morado"): "un color Rojizo Opaco 🍫",
    ("azul", "naranja"): "un color Marrón Grisáceo 🗿",
    ("naranja", "verde"): "un color Verde Seco 🍃",
    ("rojo", "rosado"): "un color Fucsia 🌺",
    ("rosado", "morado"): "un color Magenta 🔮",
    ("azul", "rosado"): "un color Lila 🍇",
    ("rosado", "verde"): "un color Verde Oliva Suave 🍃",
    ("marron", "rosado"): "un color Palo de Rosa 🌸",
    ("negro", "rosado"): "un color Rosa Oscuro 4",
    ("rojo", "morado"): "el color Morado 🍆",
    ("azul", "rojo"): "el color VIOLETA 🔮",
    ("rojo", "verde"): "un color Marrón Rojizo 🍂",
    ("marron", "rojo"): "un color Ladrillo 🧱",
    ("negro", "rojo"): "un color Rojo Oscuro / Vino 🍷",
    ("azul", "morado"): "un color Azul Violeta 🌌",
    ("verde", "morado"): "un color Azul Pétroleo Opaco 💎",
    ("marron", "morado"): "un color Berenjena Oscuro 🍆",
    ("negro", "morado"): "un color Morado Muy Oscuro 🖤",
    ("azul", "verde"): "el color Turquesa 🌊",
    ("azul", "marron"): "un color Azul Opaco 🗺️",
    ("azul", "negro"): "el color Azul Marino ⚓",
    ("marron", "verde"): "un color Verde Militar 🎖️",
    ("marron", "negro"): "el color Marrón Café Oscuro ☕",
    ("negro", "verde"): "el color Verde Pino Oscuro 🌲",
}


lista_colores = [
    "blanco", "amarillo", "naranja", "rosado", "rojo",
    "morado", "azul", "verde", "marron", "negro"
]
set_colores = set(lista_colores)
historial_mezclas = []

def mostrar_menu_opciones():
    print("\n" + "=" * 65)
    print("🧙‍♂️ PANEL DE CONTROL DEL LABORATORIO MÁGICO 🧙‍♂️")
    print("=" * 65)
    print(" 1️⃣  ➡️  Mezclar dos colores manualmente")
    print(" 2️⃣  ➡️  Mezcla SORPRESA (Aleatoria)")
    print(" 3️⃣  ➡️  Ver HISTORIAL de experimentos")
    print(" 4️⃣  ➡️  REVELAR el catálogo completo de recetas")
    print(" 5️⃣  ➡️  Salir del laboratorio")
    print("-" * 65)

def mostrar_paleta():
    print("\n🎨 PALETA DE COLORES DISPONIBLES 🎨")
    lista_visual = sorted(list(set_colores))
    texto_menu = ", ".join(lista_visual).replace("marron", "marrón").title()
    print(texto_menu)
    print("-" * 65)

def procesar_mezcla(color1, color2):
    c1_txt = "MARRÓN" if color1 == "marron" else color1.upper()
    c2_txt = "MARRÓN" if color2 == "marron" else color2.upper()

    print(f"\n💧 Echando gotas de color {c1_txt}...")
    time.sleep(1)
    print(f"💧 Echando gotas de color {c2_txt}...")
    time.sleep(1)
    print("🧪 ¡Batiendo los colores en el caldero mágico! 🪄✨")
    time.sleep(1.5)

    if color1 == color2:
        resultado = f"el mismo color {c1_txt} ✨"
    else:
        llave_combinacion = tuple(sorted([color1, color2]))
        resultado = combinaciones_magicas.get(llave_combinacion, "un color misterioso 🌌")

    print(f"\n✨ ¡Abrakadabra! Tu mezcla formó {resultado} ✨\n")

    ahora = datetime.datetime.now().strftime("%H:%M:%S")
    registro = f"[{ahora}] Mezclaste {c1_txt} + {c2_txt} ➔ {resultado}"
    historial_mezclas.append(registro)

print("¡Bienvenido al Laboratorio de Alquimia Mágica!")

while True:
    mostrar_menu_opciones()
    opcion = input("🔮 Elige qué deseas hacer (1-5): ").strip()

    if opcion == "1":
        mostrar_paleta()
        color1 = input("🎨 Introduce el PRIMER color: ").lower().strip().replace("marrón", "marron")
        color2 = input("🎨 Introduce el SEGUNDO color: ").lower().strip().replace("marrón", "marron")

        if color1 not in set_colores or color2 not in set_colores:
            print("\n❌ ¡Oh, no! Uno de los colores no existe en la paleta. Intenta de nuevo.")
            continue
        procesar_mezcla(color1, color2)

    elif opcion == "2":
        color1 = random.choice(list(set_colores))
        color2 = random.choice(list(set_colores))
        c1_txt = "MARRÓN" if color1 == "marron" else color1.upper()
        c2_txt = "MARRÓN" if color2 == "marron" else color2.upper()
        print(f"\n🎲 ¡La suerte eligió {c1_txt} y {c2_txt}!")
        procesar_mezcla(color1, color2)

    elif opcion == "3":
        print("\n📜 BITÁCORA MÁGICA HISTÓRICA:")
        if not historial_mezclas:
            print("Aún no has hecho ninguna mezcla en esta sesión.")
        else:
            for registro in historial_mezclas:
                print(registro)

    elif opcion == "4":
        print("\n🔮 CATÁLOGO COMPLETO DE COMBINACIONES MÁGICAS:")
        for llave, res in combinaciones_magicas.items():
            c1_visual = llave[0].replace("marron", "marrón").title()
            c2_visual = llave[1].replace("marron", "marrón").title()
            print(f"  • {c1_visual} + {c2_visual} genera ➔ {res}")

    elif opcion == "5":
        print("\n✨ ¡Gracias por jugar en el laboratorio mágico! ¡Hasta la próxima! 👋")
        time.sleep(1)
        sys.exit()

    else:
        print("\n❌ Opción no válida. Por favor, escribe un número del 1 al 5.")
        continue

    jugar_de_nuevo = input("\n¿Deseas regresar al menú principal? (sí/no): ").lower().strip()
    if jugar_de_nuevo not in ["si", "sí", "s", "sii", "siii"]:
        print("\n✨ ¡Gracias por jugar en el laboratorio mágico! ¡Hasta la próxima! 👋")
        time.sleep(1)
        sys.exit()