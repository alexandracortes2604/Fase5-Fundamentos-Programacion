# ---------------------------------------------------------
# UNAD - Fundamentos de Programacion
# Fase 5 - Evaluacion Final POA
# Problema 1: Nivel de compromiso de sesiones de clientes
# ---------------------------------------------------------

# Matriz: [ID del cliente, duracion en segundos, numero de clics]
sesiones = [
    [101, 250, 12],
    [102, 45, 5],
    [103, 120, 2],
    [104, 150, 6],
    [105, 200, 10]
]


def clasificar_compromiso(duracion, clics):
    """
    Recibe la duracion y el numero de clics de una sesion.
    Retorna el nivel de compromiso: Alto, Bajo o Medio.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(matriz_sesiones):
    """Recorre la matriz y muestra el ID y la clasificacion de cada cliente."""
    print("\nINFORME DE NIVEL DE COMPROMISO")
    print("--------------------------------")
    print("{:<15} {:<20}".format("ID CLIENTE", "CLASIFICACION"))
    print("--------------------------------")

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)

        print("{:<15} {:<20}".format(id_cliente, nivel))

    print("--------------------------------")


# Programa principal
generar_informe(sesiones)
