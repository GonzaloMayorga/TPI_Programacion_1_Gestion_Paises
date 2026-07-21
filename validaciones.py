def solicitar_texto_no_vacio(mensaje):
    """Solicita un texto y lo devuelve sin espacios sobrantes."""
    while True:
        texto = input(mensaje).strip()

        if texto:
            return texto

        print("Error: el texto no puede estar vacío.")


def solicitar_entero_positivo(mensaje):
    """Solicita un número entero positivo."""
    while True:
        entrada = input(mensaje).strip()

        try:
            numero = int(entrada)

            if numero > 0:
                return numero

            print("Error: el número debe ser mayor que cero.")
        except ValueError:
            print("Error: debe ingresar un número entero válido.")


def solicitar_opcion(mensaje, opciones_validas):
    """Solicita una opción hasta que pertenezca a las opciones válidas."""
    opciones = []

    for opcion in opciones_validas:
        opciones.append(str(opcion))

    while True:
        opcion = input(mensaje).strip()

        if opcion in opciones:
            return opcion

        print("Error: opción inválida.")


def solicitar_rango(nombre_dato):
    """Solicita un rango numérico positivo y valida que mínimo <= máximo."""
    while True:
        minimo = solicitar_entero_positivo(f"Ingrese {nombre_dato} mínima: ")
        maximo = solicitar_entero_positivo(f"Ingrese {nombre_dato} máxima: ")

        if minimo <= maximo:
            return minimo, maximo

        print("Error: el mínimo no puede ser mayor que el máximo.")
