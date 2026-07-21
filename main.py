from pathlib import Path

from archivo_csv import cargar_paises, guardar_paises
from operaciones import (
    actualizar_pais,
    agregar_pais,
    buscar_paises_por_nombre,
    filtrar_por_continente,
    filtrar_por_poblacion,
    filtrar_por_superficie,
    mostrar_estadisticas,
    mostrar_paises,
    ordenar_paises,
)
from validaciones import solicitar_opcion, solicitar_rango, solicitar_texto_no_vacio


def mostrar_menu_principal():
    print()
    print("1. Mostrar todos los países")
    print("2. Agregar un país")
    print("3. Actualizar un país")
    print("4. Buscar país por nombre")
    print("5. Filtrar países")
    print("6. Ordenar países")
    print("7. Mostrar estadísticas")
    print("0. Salir")


def mostrar_menu_filtros():
    print()
    print("1. Filtrar por continente")
    print("2. Filtrar por rango de población")
    print("3. Filtrar por rango de superficie")
    print("0. Volver")


def mostrar_menu_ordenamiento():
    print()
    print("Campo:")
    print("1. Nombre")
    print("2. Población")
    print("3. Superficie")
    print("0. Volver")


def guardar_cambio(ruta_csv, paises, mensaje_exito):
    if guardar_paises(ruta_csv, paises):
        print(mensaje_exito)
    else:
        print("El cambio quedó en memoria, pero no pudo guardarse en el archivo.")


def ejecutar_busqueda(paises):
    texto = solicitar_texto_no_vacio("Ingrese el nombre completo o parte del nombre: ")
    resultados = buscar_paises_por_nombre(paises, texto)

    if len(resultados) == 0:
        print("No se encontraron coincidencias.")
    else:
        mostrar_paises(resultados)


def ejecutar_filtros(paises):
    while True:
        mostrar_menu_filtros()
        opcion = solicitar_opcion("Seleccione una opción: ", ["1", "2", "3", "0"])

        if opcion == "0":
            return

        if opcion == "1":
            continente = solicitar_texto_no_vacio("Ingrese el continente: ")
            resultados = filtrar_por_continente(paises, continente)
        elif opcion == "2":
            minimo, maximo = solicitar_rango("población")
            resultados = filtrar_por_poblacion(paises, minimo, maximo)
        else:
            minimo, maximo = solicitar_rango("superficie")
            resultados = filtrar_por_superficie(paises, minimo, maximo)

        if len(resultados) == 0:
            print("No se encontraron países con ese filtro.")
        else:
            mostrar_paises(resultados)


def ejecutar_ordenamiento(paises):
    campos = {"1": "nombre", "2": "poblacion", "3": "superficie"}

    mostrar_menu_ordenamiento()
    opcion_campo = solicitar_opcion("Seleccione una opción: ", ["1", "2", "3", "0"])

    if opcion_campo == "0":
        return

    print()
    print("Sentido:")
    print("1. Ascendente")
    print("2. Descendente")
    opcion_sentido = solicitar_opcion("Seleccione una opción: ", ["1", "2"])

    descendente = opcion_sentido == "2"
    paises_ordenados = ordenar_paises(paises, campos[opcion_campo], descendente)
    mostrar_paises(paises_ordenados)


def main():
    """Punto de entrada del programa."""
    ruta_csv = Path(__file__).parent / "datos" / "paises.csv"
    paises = cargar_paises(ruta_csv)

    while True:
        mostrar_menu_principal()
        opcion = solicitar_opcion("Seleccione una opción: ", ["1", "2", "3", "4", "5", "6", "7", "0"])

        if opcion == "1":
            mostrar_paises(paises)
        elif opcion == "2":
            if agregar_pais(paises):
                guardar_cambio(ruta_csv, paises, "País agregado correctamente.")
        elif opcion == "3":
            if actualizar_pais(paises):
                guardar_cambio(ruta_csv, paises, "País actualizado correctamente.")
        elif opcion == "4":
            ejecutar_busqueda(paises)
        elif opcion == "5":
            ejecutar_filtros(paises)
        elif opcion == "6":
            ejecutar_ordenamiento(paises)
        elif opcion == "7":
            mostrar_estadisticas(paises)
        else:
            print("Programa finalizado.")
            return


if __name__ == "__main__":
    main()
