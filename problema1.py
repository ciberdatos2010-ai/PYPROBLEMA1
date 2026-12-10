def clasificar_compromiso(duracion: int, clics: int) -> str:
    """Evalúa el nivel de compromiso de una sesión según su duración y clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def leer_entero(mensaje: str) -> int:
    """Solicita un valor y repite la entrada hasta recibir un número entero."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("  Entrada no válida: ingrese un número entero.")


def cargar_sesiones(cantidad: int = 5) -> list[list[int]]:
    """Solicita por teclado los datos de cada sesión y construye la matriz."""
    matriz = []
    print(f"--- Ingreso de datos ({cantidad} sesiones) ---")

    for i in range(cantidad):
        print(f"\nSesión #{i + 1}:")
        id_cliente = i + 1
        print(f"  ID del Cliente asignado: {id_cliente:03d}")
        duracion = leer_entero("  Duración de la sesión (segundos): ")
        clics = leer_entero("  Número de clics: ")

        # Se agrega la fila [ID, duración, clics] a la matriz
        matriz.append([id_cliente, duracion, clics])

    return matriz


def generar_informe(sesiones: list[list[int]]) -> None:
    """Genera y muestra el informe de compromiso para cada sesión."""
    print(f"\n{'ID Cliente':<15} | {'Clasificación'}")
    print("-" * 32)

    for id_cliente, duracion, clics in sesiones:
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:03d}             | {nivel}")


if __name__ == "__main__":
    # 1. Crear la matriz pidiendo 5 sesiones al usuario
    matriz_sesiones = cargar_sesiones(5)

    # 2. Procesar la matriz y mostrar el informe
    generar_informe(matriz_sesiones)