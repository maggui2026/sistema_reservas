import os
from datetime import datetime
from colorama import init, Fore, Back, Style

from config import (
    TITULO_SISTEMA,
    ANCHO_PANTALLA,
    SISTEMA_AS400,
    SUBSISTEMA_AS400,
    USUARIO_AS400
)

from espacios import (
    obtener_todos_los_espacios,
    buscar_espacio_por_codigo,
    obtener_espacios_disponibles,
    obtener_tipos_de_espacio,
    # SEMANA 2: función para guardar un espacio nuevo.
    registrar_espacio,
    # ===== INICIO SEMANA 3 =====
    # SEMANA 3: función para actualizar un espacio existente.
    actualizar_espacio,
    # ===== FIN SEMANA 3 =====
    # ===== INICIO SEMANA 4 =====
    # SEMANA 4: función para eliminar un espacio existente.
    eliminar_espacio,
    # ===== FIN SEMANA 4 =====
    # ===== INICIO PARCIAL - RESERVAS =====
    reservar_espacio,
    liberar_espacio,
    obtener_historial_reservas
    # ===== FIN PARCIAL - RESERVAS =====
)

# Inicializa Colorama para estilo terminal verde IBM AS/400
init(autoreset=True)

VERDE_AS400 = Fore.GREEN + Style.BRIGHT
CIAN_AS400 = Fore.CYAN + Style.BRIGHT
BLANCO_AS400 = Fore.WHITE + Style.BRIGHT
AMARILLO_AS400 = Fore.YELLOW + Style.BRIGHT
ROJO_AS400 = Fore.RED + Style.BRIGHT


def limpiar_pantalla():
    """
    Limpia la terminal dependiendo del sistema operativo.
    """

    os.system("cls" if os.name == "nt" else "clear")


def linea(caracter="="):
    """
    Imprime una línea utilizando el ancho definido con color estilo AS/400.
    """

    print(CIAN_AS400 + (caracter * ANCHO_PANTALLA))


def barra_superior_as400(codigo_pantalla="MNUSPC00"):
    """
    Renderiza la cabecera técnica característica de una terminal IBM AS/400.
    """

    ahora = datetime.now()
    fecha_str = ahora.strftime("%d/%m/%y")
    hora_str = ahora.strftime("%H:%M:%S")

    izq = f" {codigo_pantalla:<12} {SISTEMA_AS400}"
    der = f"Fecha: {fecha_str}  Hora: {hora_str} "
    espacios_centro = max(1, ANCHO_PANTALLA - len(izq) - len(der))

    print(CIAN_AS400 + izq + (" " * espacios_centro) + der)
    print(
        VERDE_AS400
        + f" Subsistema . . : {SUBSISTEMA_AS400:<15}"
        + f"Usuario . . : {USUARIO_AS400}"
    )


def barra_inferior_as400(teclas="F3=Salir   F5=Actualizar   F12=Cancelar"):
    """
    Renderiza la barra inferior de teclas de función estilo AS/400.
    """

    print()
    linea("-")
    print(CIAN_AS400 + f" {teclas}")
    linea("=")


def titulo(texto, codigo_pantalla="DSPSPC01"):
    """
    Muestra encabezados centrados con estética IBM AS/400.
    """

    barra_superior_as400(codigo_pantalla)
    linea("=")
    print(BLANCO_AS400 + texto.center(ANCHO_PANTALLA))
    linea("=")


def pausa():

    print()
    input(VERDE_AS400 + "Presione ENTER para continuar... ===> ")


def menu_principal():

    limpiar_pantalla()

    titulo(TITULO_SISTEMA, "MNUSPC00")

    print(VERDE_AS400 + " Seleccione una de las siguientes opciones:\n")
    print(VERDE_AS400 + "     1. Listar espacios")
    print(VERDE_AS400 + "     2. Consultar espacio")
    print(VERDE_AS400 + "     3. Ver espacios disponibles")
    print(VERDE_AS400 + "     4. Ver tipos de espacios")
    # SEMANA 2: nueva opción del menú.
    print(VERDE_AS400 + "     5. Registrar espacio")
    # ===== INICIO SEMANA 3 =====
    # SEMANA 3: nueva opción del menú.
    print(VERDE_AS400 + "     6. Actualizar espacio")
    # ===== FIN SEMANA 3 =====
    # ===== INICIO SEMANA 4 =====
    # SEMANA 4: nueva opción del menú.
    print(VERDE_AS400 + "     7. Eliminar espacio")
    # ===== FIN SEMANA 4 =====
    # ===== INICIO PARCIAL - RESERVAS =====
    print(AMARILLO_AS400 + "     8. Reservar espacio")
    print(AMARILLO_AS400 + "     9. Liberar espacio / Ver historial de reservas")
    # ===== FIN PARCIAL - RESERVAS =====
    print(VERDE_AS400 + "    10. Salir")

    barra_inferior_as400("F3=Salir (Opción 10)   ENTER=Ejecutar selección")

    opcion = input(VERDE_AS400 + " Selección o mandato ===> ").strip()

    return opcion


def mostrar_tabla(espacios):

    if not espacios:

        print()
        print(AMARILLO_AS400 + "No existen registros para mostrar.")

        return

    print()

    print(
        BLANCO_AS400
        + f"{'CÓDIGO':<10}"
        + f"{'NOMBRE':<30}"
        + f"{'TIPO':<16}"
        + f"{'CAP.':<7}"
        + f"{'ESTADO':<15}"
    )

    linea("-")

    for espacio in espacios:

        color_estado = (
            VERDE_AS400 if espacio["estado"] == "DISPONIBLE" else ROJO_AS400
        )

        print(
            VERDE_AS400
            + f"{espacio['codigo']:<10}"
            + f"{espacio['nombre'][:28]:<30}"
            + f"{espacio['tipo'][:14]:<16}"
            + f"{espacio['capacidad']:<7}"
            + color_estado
            + f"{espacio['estado']:<15}"
        )


def listar_espacios():

    limpiar_pantalla()

    titulo("LISTADO GENERAL DE ESPACIOS", "DSPSPC01")

    espacios = obtener_todos_los_espacios()

    mostrar_tabla(espacios)

    print()

    linea("-")

    print(BLANCO_AS400 + f"Total de espacios registrados: {len(espacios)}")

    pausa()


def consultar_espacio():

    limpiar_pantalla()

    titulo("CONSULTA DE ESPACIO", "DSPSPC02")

    print()

    codigo = input(
        VERDE_AS400 + "Ingrese el código del espacio ===> "
    ).strip()

    if codigo == "":

        print()
        print(ROJO_AS400 + "Debe ingresar un código.")

        pausa()

        return

    espacio = buscar_espacio_por_codigo(codigo)

    if espacio is None:

        print()
        print(ROJO_AS400 + "Espacio no encontrado.")

        pausa()

        return

    print()

    linea("-")

    color_estado = (
        VERDE_AS400 if espacio["estado"] == "DISPONIBLE" else ROJO_AS400
    )

    print(VERDE_AS400 + f"Código . . . . . : {BLANCO_AS400}{espacio['codigo']}")
    print(VERDE_AS400 + f"Nombre . . . . . : {BLANCO_AS400}{espacio['nombre']}")
    print(VERDE_AS400 + f"Tipo . . . . . . : {BLANCO_AS400}{espacio['tipo']}")
    print(VERDE_AS400 + f"Capacidad  . . . : {BLANCO_AS400}{espacio['capacidad']} personas")
    print(VERDE_AS400 + f"Ubicación  . . . : {BLANCO_AS400}{espacio['ubicacion']}")
    print(VERDE_AS400 + f"Estado . . . . . : {color_estado}{espacio['estado']}")

    linea("-")

    pausa()


# SEMANA 2: pantalla, validación y registro de un espacio nuevo.
def registrar_nuevo_espacio():
    """
    Solicita los datos de un espacio y lo guarda si son válidos.
    """

    limpiar_pantalla()

    titulo("REGISTRO DE ESPACIO", "ADDSPC01")

    print()

    codigo = input(VERDE_AS400 + "Código . . . . . . . . . ===> ").strip()
    nombre = input(VERDE_AS400 + "Nombre . . . . . . . . . ===> ").strip()
    tipo = input(VERDE_AS400 + "Tipo . . . . . . . . . . ===> ").strip()
    capacidad_texto = input(VERDE_AS400 + "Capacidad  . . . . . . . ===> ").strip()
    ubicacion = input(VERDE_AS400 + "Ubicación (opcional) . . ===> ").strip()

    if codigo == "" or nombre == "" or tipo == "":

        print()
        print(ROJO_AS400 + "Código, nombre y tipo son obligatorios.")

        pausa()

        return

    try:
        capacidad = int(capacidad_texto)

    except ValueError:

        print()
        print(ROJO_AS400 + "La capacidad debe ser un número entero.")

        pausa()

        return

    if capacidad <= 0:

        print()
        print(ROJO_AS400 + "La capacidad debe ser mayor que cero.")

        pausa()

        return

    if buscar_espacio_por_codigo(codigo) is not None:

        print()
        print(ROJO_AS400 + "Ya existe un espacio con ese código.")

        pausa()

        return

    registrado = registrar_espacio(
        codigo,
        nombre,
        tipo,
        capacidad,
        ubicacion
    )

    print()

    if registrado:
        print(BLANCO_AS400 + "Espacio registrado correctamente.")

    else:
        print(ROJO_AS400 + "No se pudo registrar: el código ya existe.")

    pausa()


# ===== INICIO SEMANA 3 =====
# SEMANA 3: pantalla para editar datos sin cambiar el código.
def actualizar_datos_espacio():
    """
    Solicita un código y actualiza los datos editables del espacio.
    """

    limpiar_pantalla()

    titulo("ACTUALIZACIÓN DE ESPACIO", "CHGSPC01")

    print()

    codigo = input(VERDE_AS400 + "Código del espacio a actualizar ===> ").strip()

    if codigo == "":

        print()
        print(ROJO_AS400 + "Debe ingresar un código.")

        pausa()

        return

    espacio = buscar_espacio_por_codigo(codigo)

    if espacio is None:

        print()
        print(ROJO_AS400 + "Espacio no encontrado.")

        pausa()

        return

    print()
    print(CIAN_AS400 + "Presione ENTER para conservar el valor actual.")
    print()

    nombre = input(VERDE_AS400 + f"Nombre [{espacio['nombre']}] ===> ").strip()
    tipo = input(VERDE_AS400 + f"Tipo [{espacio['tipo']}] ===> ").strip()
    capacidad_texto = input(
        VERDE_AS400 + f"Capacidad [{espacio['capacidad']}] ===> "
    ).strip()

    ubicacion_actual = espacio["ubicacion"] or ""
    ubicacion = input(VERDE_AS400 + f"Ubicación [{ubicacion_actual}] ===> ").strip()

    if nombre == "":
        nombre = espacio["nombre"]

    if tipo == "":
        tipo = espacio["tipo"]

    if capacidad_texto == "":
        capacidad = espacio["capacidad"]

    else:
        try:
            capacidad = int(capacidad_texto)

        except ValueError:

            print()
            print(ROJO_AS400 + "La capacidad debe ser un número entero.")

            pausa()

            return

    if capacidad <= 0:

        print()
        print(ROJO_AS400 + "La capacidad debe ser mayor que cero.")

        pausa()

        return

    if ubicacion == "":
        ubicacion = ubicacion_actual

    actualizado = actualizar_espacio(
        espacio["codigo"],
        nombre,
        tipo,
        capacidad,
        ubicacion
    )

    print()

    if actualizado:
        print(BLANCO_AS400 + "Espacio actualizado correctamente.")

    else:
        print(ROJO_AS400 + "No se pudo actualizar el espacio.")

    pausa()
# ===== FIN SEMANA 3 =====


# ===== INICIO SEMANA 4 =====
# SEMANA 4: pantalla de confirmación y eliminación de un espacio.
def eliminar_datos_espacio():
    """
    Busca un espacio por código y lo elimina después de confirmarlo.
    """

    limpiar_pantalla()

    titulo("ELIMINACIÓN DE ESPACIO", "DLTSPC01")

    print()

    codigo = input(VERDE_AS400 + "Código del espacio a eliminar ===> ").strip()

    if codigo == "":

        print()
        print(ROJO_AS400 + "Debe ingresar un código.")

        pausa()

        return

    espacio = buscar_espacio_por_codigo(codigo)

    if espacio is None:

        print()
        print(ROJO_AS400 + "Espacio no encontrado.")

        pausa()

        return

    print()
    print(VERDE_AS400 + f"Código . . . : {BLANCO_AS400}{espacio['codigo']}")
    print(VERDE_AS400 + f"Nombre . . . : {BLANCO_AS400}{espacio['nombre']}")
    print(VERDE_AS400 + f"Tipo . . . . : {BLANCO_AS400}{espacio['tipo']}")
    print()

    confirmacion = input(
        AMARILLO_AS400 + "¿Confirma eliminar este espacio? (S/N) ===> "
    ).strip().upper()

    if confirmacion != "S":

        print()
        print(CIAN_AS400 + "Eliminación cancelada.")

        pausa()

        return

    eliminado = eliminar_espacio(espacio["codigo"])

    print()

    if eliminado:
        print(BLANCO_AS400 + "Espacio eliminado correctamente.")

    else:
        print(ROJO_AS400 + "No se pudo eliminar el espacio.")

    pausa()
# ===== FIN SEMANA 4 =====


def listar_disponibles():

    limpiar_pantalla()

    titulo("ESPACIOS DISPONIBLES", "DSPSPC03")

    espacios = obtener_espacios_disponibles()

    mostrar_tabla(espacios)

    print()

    linea("-")

    print(
        BLANCO_AS400
        + f"Cantidad de espacios disponibles: {len(espacios)}"
    )

    pausa()


def listar_tipos():

    limpiar_pantalla()

    titulo("TIPOS DE ESPACIOS", "DSPTYP01")

    tipos = obtener_tipos_de_espacio()

    print()

    if not tipos:

        print(AMARILLO_AS400 + "No existen tipos registrados.")

    else:

        tipos_ordenados = sorted(tipos)

        contador = 1

        for tipo in tipos_ordenados:

            print(VERDE_AS400 + f"  {contador}. {BLANCO_AS400}{tipo}")

            contador += 1

    print()

    linea("-")

    print(BLANCO_AS400 + f"Cantidad de tipos diferentes: {len(tipos)}")

    pausa()


# ===== INICIO PARCIAL - PANTALLAS DE RESERVA =====
def gestionar_reserva_espacio():
    """
    Permite reservar un espacio que esté en estado DISPONIBLE.
    """

    limpiar_pantalla()

    titulo("RESERVAR ESPACIO", "RSVSPC01")

    disponibles = obtener_espacios_disponibles()

    if not disponibles:
        print()
        print(ROJO_AS400 + "No hay espacios disponibles para reservar en este momento.")
        pausa()
        return

    mostrar_tabla(disponibles)
    print()
    linea("-")

    codigo = input(VERDE_AS400 + "Código del espacio a reservar ===> ").strip()

    if codigo == "":
        print()
        print(ROJO_AS400 + "Debe ingresar un código.")
        pausa()
        return

    espacio = buscar_espacio_por_codigo(codigo)

    if espacio is None:
        print()
        print(ROJO_AS400 + "Espacio no encontrado.")
        pausa()
        return

    if espacio["estado"] != "DISPONIBLE":
        print()
        print(ROJO_AS400 + f"El espacio {espacio['codigo']} no está disponible (Estado: {espacio['estado']}).")
        pausa()
        return

    solicitante = input(VERDE_AS400 + "Nombre del solicitante . . . . ===> ").strip()
    fecha_reserva = input(VERDE_AS400 + "Fecha (DD/MM/AAAA) . . . . . . ===> ").strip()
    horario = input(VERDE_AS400 + "Horario (ej. 08:00 - 10:00)  ===> ").strip()

    if solicitante == "" or fecha_reserva == "" or horario == "":
        print()
        print(ROJO_AS400 + "Todos los datos de la reserva son obligatorios.")
        pausa()
        return

    if reservar_espacio(espacio["codigo"], solicitante, fecha_reserva, horario):
        print()
        print(BLANCO_AS400 + f"Reserva confirmada para {espacio['codigo']} ({espacio['nombre']}).")
    else:
        print()
        print(ROJO_AS400 + "No se pudo completar la reserva.")

    pausa()


def gestionar_liberacion_y_historial():
    """
    Muestra el historial de reservas de la sesión y permite liberar un espacio ocupado.
    """

    limpiar_pantalla()

    titulo("LIBERAR ESPACIO / HISTORIAL DE RESERVAS", "RELSPC01")

    historial = obtener_historial_reservas()

    print()
    print(CIAN_AS400 + "HISTORIAL DE RESERVAS EN SESIÓN:")
    linea("-")

    if not historial:
        print(AMARILLO_AS400 + "Aún no se han registrado reservas en esta sesión.")
    else:
        for idx, res in enumerate(historial, start=1):
            print(
                VERDE_AS400
                + f" {idx}. [{res['codigo']}] {res['nombre_espacio']} | "
                + f"Solicitante: {BLANCO_AS400}{res['solicitante']}{VERDE_AS400} | "
                + f"{res['fecha']} ({res['horario']})"
            )

    print()
    linea("-")
    codigo = input(
        VERDE_AS400 + "Ingrese código de espacio a LIBERAR (o ENTER para volver) ===> "
    ).strip()

    if codigo == "":
        return

    espacio = buscar_espacio_por_codigo(codigo)

    if espacio is None:
        print()
        print(ROJO_AS400 + "Espacio no encontrado.")
        pausa()
        return

    if espacio["estado"] == "DISPONIBLE":
        print()
        print(AMARILLO_AS400 + "Ese espacio ya se encuentra DISPONIBLE.")
        pausa()
        return

    if liberar_espacio(espacio["codigo"]):
        print()
        print(BLANCO_AS400 + f"Espacio {espacio['codigo']} liberado. Estado actual: DISPONIBLE.")
    else:
        print()
        print(ROJO_AS400 + "No se pudo liberar el espacio.")

    pausa()
# ===== FIN PARCIAL - PANTALLAS DE RESERVA =====


def ejecutar_sistema():

    while True:

        opcion = menu_principal()

        if opcion == "1":

            listar_espacios()

        elif opcion == "2":

            consultar_espacio()

        elif opcion == "3":

            listar_disponibles()

        elif opcion == "4":

            listar_tipos()

        # SEMANA 2: registro de espacios desde el menú principal.
        elif opcion == "5":

            registrar_nuevo_espacio()

        # ===== INICIO SEMANA 3 =====
        # SEMANA 3: actualización de espacios desde el menú principal.
        elif opcion == "6":

            actualizar_datos_espacio()

        # ===== FIN SEMANA 3 =====
        # ===== INICIO SEMANA 4 =====
        # SEMANA 4: eliminación de espacios desde el menú principal.
        elif opcion == "7":

            eliminar_datos_espacio()

        # ===== FIN SEMANA 4 =====
        # ===== INICIO PARCIAL - RESERVAS =====
        elif opcion == "8":

            gestionar_reserva_espacio()

        elif opcion == "9":

            gestionar_liberacion_y_historial()

        # ===== FIN PARCIAL - RESERVAS =====
        elif opcion == "10":

            limpiar_pantalla()

            titulo(TITULO_SISTEMA, "SIGNOFF")

            print()
            print(
                VERDE_AS400
                + "Sesión IBM AS/400 finalizada correctamente."
                .center(ANCHO_PANTALLA)
            )
            print()

            break

        else:

            print()
            print(ROJO_AS400 + "Opción incorrecta.")

            pausa()


if __name__ == "__main__":

    ejecutar_sistema()