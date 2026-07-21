from validaciones import (
    solicitar_entero_positivo,
    solicitar_opcion,
    solicitar_texto_no_vacio,
)


def _formatear_numero(numero):
    return f"{numero:,}".replace(",", ".")


def _formatear_decimal(numero):
    texto = f"{numero:,.2f}"
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


def _nombre_normalizado(nombre):
    return nombre.strip().casefold()


def _pais_duplicado(paises, nombre):
    nombre_buscado = _nombre_normalizado(nombre)

    for pais in paises:
        if _nombre_normalizado(pais["nombre"]) == nombre_buscado:
            return True

    return False


def mostrar_paises(paises):
    """Muestra los países en formato de tabla."""
    if len(paises) == 0:
        print("No hay países para mostrar.")
        return

    ancho_nombre = 20
    ancho_poblacion = 15
    ancho_superficie = 15
    ancho_continente = 15

    for pais in paises:
        ancho_nombre = max(ancho_nombre, len(pais["nombre"]))
        ancho_continente = max(ancho_continente, len(pais["continente"]))

    encabezado = (
        f"{'Nombre':<{ancho_nombre}}  "
        f"{'Población':>{ancho_poblacion}}  "
        f"{'Superficie':>{ancho_superficie}}  "
        f"{'Continente':<{ancho_continente}}"
    )

    print(encabezado)
    print("-" * len(encabezado))

    for pais in paises:
        print(
            f"{pais['nombre']:<{ancho_nombre}}  "
            f"{_formatear_numero(pais['poblacion']):>{ancho_poblacion}}  "
            f"{_formatear_numero(pais['superficie']):>{ancho_superficie}}  "
            f"{pais['continente']:<{ancho_continente}}"
        )


def agregar_pais(paises):
    """Agrega un país si el nombre no está repetido."""
    nombre = solicitar_texto_no_vacio("Ingrese el nombre del país: ")

    if _pais_duplicado(paises, nombre):
        print("Error: ya existe un país con ese nombre.")
        return False

    poblacion = solicitar_entero_positivo("Ingrese la población: ")
    superficie = solicitar_entero_positivo("Ingrese la superficie: ")
    continente = solicitar_texto_no_vacio("Ingrese el continente: ")

    paises.append(
        {
            "nombre": nombre,
            "poblacion": poblacion,
            "superficie": superficie,
            "continente": continente,
        }
    )

    return True


def buscar_paises_por_nombre(paises, texto):
    """Busca países por coincidencia exacta o parcial de nombre."""
    texto_buscado = _nombre_normalizado(texto)
    resultados = []

    for pais in paises:
        if texto_buscado in _nombre_normalizado(pais["nombre"]):
            resultados.append(pais)

    return resultados


def _seleccionar_pais(resultados, texto_buscado):
    for pais in resultados:
        if _nombre_normalizado(pais["nombre"]) == _nombre_normalizado(texto_buscado):
            return pais

    if len(resultados) == 1:
        return resultados[0]

    print("Se encontraron varios países:")

    for indice, pais in enumerate(resultados, start=1):
        print(f"{indice}. {pais['nombre']}")

    opciones = []

    for indice in range(1, len(resultados) + 1):
        opciones.append(str(indice))

    opcion = solicitar_opcion("Seleccione un país: ", opciones)
    return resultados[int(opcion) - 1]


def actualizar_pais(paises):
    """Actualiza población y superficie de un país existente."""
    texto = solicitar_texto_no_vacio("Ingrese el nombre o parte del nombre del país: ")
    resultados = buscar_paises_por_nombre(paises, texto)

    if len(resultados) == 0:
        print("No se encontraron países con ese nombre.")
        return False

    pais = _seleccionar_pais(resultados, texto)

    print(f"Actualizando datos de {pais['nombre']}.")
    pais["poblacion"] = solicitar_entero_positivo("Ingrese la nueva población: ")
    pais["superficie"] = solicitar_entero_positivo("Ingrese la nueva superficie: ")

    return True


def filtrar_por_continente(paises, continente):
    """Filtra países por continente."""
    continente_buscado = continente.strip().casefold()
    resultados = []

    for pais in paises:
        if pais["continente"].casefold() == continente_buscado:
            resultados.append(pais)

    return resultados


def filtrar_por_poblacion(paises, minimo, maximo):
    """Filtra países por rango de población."""
    resultados = []

    for pais in paises:
        if minimo <= pais["poblacion"] <= maximo:
            resultados.append(pais)

    return resultados


def filtrar_por_superficie(paises, minimo, maximo):
    """Filtra países por rango de superficie."""
    resultados = []

    for pais in paises:
        if minimo <= pais["superficie"] <= maximo:
            resultados.append(pais)

    return resultados


def ordenar_paises(paises, campo, descendente=False):
    """Devuelve una lista ordenada sin modificar la original."""
    if campo == "nombre":
        return sorted(paises, key=lambda pais: pais["nombre"].casefold(), reverse=descendente)

    if campo == "poblacion":
        return sorted(paises, key=lambda pais: pais["poblacion"], reverse=descendente)

    if campo == "superficie":
        return sorted(paises, key=lambda pais: pais["superficie"], reverse=descendente)

    print("Error: campo de ordenamiento inválido.")
    return paises.copy()


def obtener_pais_mayor_poblacion(paises):
    """Devuelve el país con mayor población."""
    if len(paises) == 0:
        return None

    return max(paises, key=lambda pais: pais["poblacion"])


def obtener_pais_menor_poblacion(paises):
    """Devuelve el país con menor población."""
    if len(paises) == 0:
        return None

    return min(paises, key=lambda pais: pais["poblacion"])


def calcular_promedio_poblacion(paises):
    """Calcula el promedio de población."""
    if len(paises) == 0:
        return 0.0

    total = 0

    for pais in paises:
        total += pais["poblacion"]

    return total / len(paises)


def calcular_promedio_superficie(paises):
    """Calcula el promedio de superficie."""
    if len(paises) == 0:
        return 0.0

    total = 0

    for pais in paises:
        total += pais["superficie"]

    return total / len(paises)


def contar_paises_por_continente(paises):
    """Cuenta países por continente."""
    conteo = {}

    for pais in paises:
        continente = pais["continente"]

        if continente in conteo:
            conteo[continente] += 1
        else:
            conteo[continente] = 1

    return conteo


def mostrar_estadisticas(paises):
    """Muestra estadísticas básicas de los países."""
    if len(paises) == 0:
        print("No hay países para calcular estadísticas.")
        return

    mayor = obtener_pais_mayor_poblacion(paises)
    menor = obtener_pais_menor_poblacion(paises)
    promedio_poblacion = calcular_promedio_poblacion(paises)
    promedio_superficie = calcular_promedio_superficie(paises)
    conteo_continentes = contar_paises_por_continente(paises)

    print("Estadísticas")
    print("------------")
    print(f"País con mayor población: {mayor['nombre']} ({_formatear_numero(mayor['poblacion'])})")
    print(f"País con menor población: {menor['nombre']} ({_formatear_numero(menor['poblacion'])})")
    print(f"Promedio de población: {_formatear_decimal(promedio_poblacion)}")
    print(f"Promedio de superficie: {_formatear_decimal(promedio_superficie)}")
    print("Cantidad de países por continente:")

    for continente, cantidad in conteo_continentes.items():
        print(f"- {continente}: {cantidad}")
