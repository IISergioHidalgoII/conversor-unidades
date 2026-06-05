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
    print("2. Salir")
    print("=================================")

def main():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opcion: ").strip()
        if opcion == "1":
            menu_longitud()
        elif opcion == "2":
            print("Bye!")
            break
        else:
            print("Opcion no valida.")

if __name__ == "__main__":
    main()
