import csv


COLUMNAS_REQUERIDAS = ["nombre", "poblacion", "superficie", "continente"]


def _fila_tiene_columnas(lector):
    if lector.fieldnames is None:
        print("Error: el archivo CSV no tiene encabezados.")
        return False

    for columna in COLUMNAS_REQUERIDAS:
        if columna not in lector.fieldnames:
            print(f"Error: falta la columna requerida '{columna}'.")
            return False

    return True


def _convertir_fila(fila, numero_fila):
    pais = {}

    try:
        for columna in COLUMNAS_REQUERIDAS:
            valor_original = fila[columna]

            if valor_original is None:
                print(f"Fila {numero_fila}: hay campos vacíos. Se omite la fila.")
                return None

            valor = valor_original.strip()

            if valor == "":
                print(f"Fila {numero_fila}: hay campos vacíos. Se omite la fila.")
                return None

            pais[columna] = valor

        pais["poblacion"] = int(pais["poblacion"])
        pais["superficie"] = int(pais["superficie"])

        if pais["poblacion"] <= 0 or pais["superficie"] <= 0:
            print(f"Fila {numero_fila}: población o superficie inválida. Se omite la fila.")
            return None

        return pais
    except ValueError:
        print(f"Fila {numero_fila}: población y superficie deben ser números enteros. Se omite la fila.")
    except KeyError as error:
        print(f"Fila {numero_fila}: falta el campo {error}. Se omite la fila.")

    return None


def cargar_paises(ruta_archivo):
    """Carga países desde un archivo CSV."""
    paises = []

    try:
        with open(ruta_archivo, mode="r", encoding="utf-8-sig", newline="") as archivo:
            lector = csv.DictReader(archivo)

            if not _fila_tiene_columnas(lector):
                return []

            for numero_fila, fila in enumerate(lector, start=2):
                pais = _convertir_fila(fila, numero_fila)

                if pais is not None:
                    paises.append(pais)

        return paises
    except FileNotFoundError:
        print("Error: no se encontró el archivo CSV.")
    except PermissionError:
        print("Error: no hay permisos para leer el archivo CSV.")
    except ValueError:
        print("Error: el archivo CSV contiene datos numéricos inválidos.")
    except KeyError:
        print("Error: el archivo CSV no tiene la estructura esperada.")
    except csv.Error as error:
        print(f"Error al leer el archivo CSV: {error}")

    return []


def guardar_paises(ruta_archivo, paises):
    """Guarda la lista de países en un archivo CSV."""
    try:
        with open(ruta_archivo, mode="w", encoding="utf-8", newline="") as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=COLUMNAS_REQUERIDAS)
            escritor.writeheader()

            for pais in paises:
                escritor.writerow(
                    {
                        "nombre": pais["nombre"],
                        "poblacion": pais["poblacion"],
                        "superficie": pais["superficie"],
                        "continente": pais["continente"],
                    }
                )

        return True
    except PermissionError:
        print("Error: no hay permisos para escribir el archivo CSV.")
    except OSError as error:
        print(f"Error al guardar el archivo CSV: {error}")
    except ValueError as error:
        print(f"Error al guardar el archivo CSV: {error}")
    except csv.Error as error:
        print(f"Error al escribir el archivo CSV: {error}")
    except KeyError as error:
        print(f"Error: falta el campo {error} en un país.")

    return False
