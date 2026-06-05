# ==================== Conversion de peso ====================

a_kg_peso = {
    "kg": 1, "g": 0.001, "mg": 0.000001,
    "lb": 0.453592, "oz": 0.0283495,
}

def convertir_peso(valor, origen, destino):
    if origen not in a_kg_peso or destino not in a_kg_peso:
        return None
    return valor * a_kg_peso[origen] / a_kg_peso[destino]

def menu_peso():
    unidades = list(a_kg_peso.keys())
    print("\nUnidades disponibles: " + ", ".join(unidades))
    try:
        valor = float(input("Valor a convertir: "))
        origen = input("De: ").strip().lower()
        destino = input("A: ").strip().lower()
        resultado = convertir_peso(valor, origen, destino)
        if resultado is None:
            print("Unidad no reconocida.")
        else:
            print(f"Resultado: {valor} {origen} = {resultado:.4f} {destino}")
    except ValueError:
        print("Valor invalido.")

# ==================== Conversion de temperatura ====================

def convertir_temperatura(valor, origen, destino):
    if origen == destino:
        return valor
    if origen == "c":
        en_celsius = valor
    elif origen == "f":
        en_celsius = (valor - 32) * 5 / 9
    elif origen == "k":
        en_celsius = valor - 273.15
    else:
        return None
    if destino == "c":
        return en_celsius
    elif destino == "f":
        return en_celsius * 9 / 5 + 32
    elif destino == "k":
        return en_celsius + 273.15
    return None

def menu_temperatura():
    print("\nUnidades disponibles: c (Celsius), f (Fahrenheit), k (Kelvin)")
    try:
        valor = float(input("Valor a convertir: "))
        origen = input("De: ").strip().lower()
        destino = input("A: ").strip().lower()
        resultado = convertir_temperatura(valor, origen, destino)
        if resultado is None:
            print("Unidad no reconocida.")
        else:
            print(f"Resultado: {valor} {origen} = {resultado:.4f} {destino}")
    except ValueError:
        print("Valor invalido.")

# ==================== Conversion de longitud ====================

def convertir_longitud(valor, origen, destino):
    a_metros = {
        "km": 1000,
        "m":  1,
        "cm": 0.01,
        "mm": 0.001,
        "mi": 1609.344,
        "ft": 0.3048,
        "in": 0.0254,
    }
    if origen not in a_metros or destino not in a_metros:
        return None
    return valor * a_metros[origen] / a_metros[destino]

def menu_longitud():
    unidades = list(a_metros_longitud.keys())
    print("\nUnidades disponibles: " + ", ".join(unidades))
    try:
        valor = float(input("Valor a convertir: "))
        origen = input("De: ").strip().lower()
        destino = input("A: ").strip().lower()
        resultado = convertir_longitud(valor, origen, destino)
        if resultado is None:
            print("Unidad no reconocida.")
        else:
            print(f"Resultado: {valor} {origen} = {resultado:.4f} {destino}")
    except ValueError:
        print("Valor invalido.")

a_metros_longitud = {
    "km": 1000, "m": 1, "cm": 0.01, "mm": 0.001,
    "mi": 1609.344, "ft": 0.3048, "in": 0.0254,
}

# ==================== Menu principal ====================

def mostrar_menu():
    print("\n===== Conversor de Unidades =====")
    print("1. Longitud")
    print("2. Peso")
    print("3. Temperatura")
    print("4. Salir")
    print("=================================")

def main():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opcion: ").strip()
        if opcion == "1":
            menu_longitud()
        elif opcion == "2":
            menu_peso()
        elif opcion == "3":
            menu_temperatura()
        elif opcion == "4":
            print("Bye!")
            break
        else:
            print("Opcion no valida.")

if __name__ == "__main__":
    main()
