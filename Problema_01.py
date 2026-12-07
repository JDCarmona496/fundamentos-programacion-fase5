# Universidad Nacional Abierta y a Distancia (UNAD)
# Curso: Fundamentos de Programación (213022)
# Fase 5: Evaluación Final POA - Problema 1
# Clasificación del nivel de compromiso de clientes


def clasificar_compromiso(duracion, clics):
    """Retorna el nivel de compromiso de una sesión."""
    # Compromiso alto: se deben cumplir ambas condiciones.
    if duracion > 180 and clics > 8:
        return "Alto"

    # Compromiso bajo: basta con cumplir una de las condiciones.
    elif duracion < 60 or clics < 3:
        return "Bajo"

    # Los demás casos corresponden al compromiso medio.
    else:
        return "Medio"


def main():
    """Procesa la matriz de sesiones y presenta el informe final."""
    # Cada fila contiene: [ID del cliente, duración en segundos, clics].
    sesiones = [
        ["CLI001", 240, 12],
        ["CLI002", 120, 5],
        ["CLI003", 45, 2],
        ["CLI004", 200, 10],
        ["CLI005", 90, 1],
        ["CLI006", 180, 9],
        ["CLI007", 181, 9],
        ["CLI008", 60, 3],
        ["CLI009", 59, 10],
        ["CLI010", 200, 8]
    ]

    # Presentación del encabezado del informe.
    print("=" * 36)
    print("  INFORME DE COMPROMISO DE CLIENTES")
    print("=" * 36)
    print()
    print(f"{'ID CLIENTE':<17}{'CLASIFICACION'}")
    print("-" * 36)

    # Recorrer todas las filas de la matriz.
    for sesion in sesiones:
        # Extraer los tres datos de la sesión actual.
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        # Invocar la función y almacenar la clasificación retornada.
        clasificacion = clasificar_compromiso(duracion, clics)

        # Mostrar el identificador y el resultado de cada sesión.
        print(f"{id_cliente:<17}{clasificacion}")

    # Finalización del informe.
    print("-" * 36)
    print("Fin del informe")


# Ejecutar el programa principal solo al iniciar este archivo directamente.
if __name__ == "__main__":
    main()
