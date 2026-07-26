# Gestión de Datos de Países en Python

## Descripción

Aplicación de consola desarrollada en Python para gestionar información
de países almacenada en un archivo CSV.

El sistema permite agregar y actualizar países, realizar búsquedas,
aplicar filtros, ordenar información y calcular estadísticas básicas.

## Autor

- Nombre: Gonzalo Gabriel Mayorga
- Carrera: Tecnicatura Universitaria en Programación
- Materia: Programación 1
- Modalidad: Trabajo individual

## Tecnologías utilizadas

- Python 3
- Biblioteca estándar `csv`
- Listas
- Diccionarios
- Funciones
- Archivos CSV

## Funcionalidades

- Mostrar todos los países.
- Agregar países.
- Actualizar población y superficie.
- Buscar países por coincidencia exacta o parcial.
- Filtrar por continente.
- Filtrar por rango de población.
- Filtrar por rango de superficie.
- Ordenar por nombre, población o superficie.
- Mostrar estadísticas generales.
- Validar entradas incorrectas.

## Estructura del proyecto

```text
tpi-programacion-1-paises/
├── main.py
├── archivo_csv.py
├── operaciones.py
├── validaciones.py
├── datos/
│   └── paises.csv
├── documentacion/
│   └── TPI_Programacion_1_Gestion_Paises.pdf
├── capturas/
├── README.md
└── .gitignore
```

## Requisitos

- Python 3.x
- No se requieren librerías externas.

## Ejecución

Abrir una terminal en la raíz del proyecto y ejecutar:

```bash
python3 main.py
```

En Windows también puede utilizarse:

```bash
python main.py
```

## Formato del archivo CSV

```csv
nombre,poblacion,superficie,continente
Argentina,45376763,2780400,América
```

## Ejemplo de uso

```text
1. Mostrar todos los países
2. Agregar un país
3. Actualizar un país
4. Buscar país por nombre
5. Filtrar países
6. Ordenar países
7. Mostrar estadísticas
0. Salir
```

## Video demostrativo

[Ver video demostrativo](https://drive.google.com/file/d/1osqbO_610PkpSLW3Ush7qSHUXvMHQLVR/view?usp=sharing)

## Documentación

La documentación académica y técnica se encuentra en:

`documentacion/TPI_Programacion_1_Gestion_Paises.pdf`

## Repositorio

[Ver repositorio público en GitHub](https://github.com/GonzaloMayorga/TPI_Programacion_1_Gestion_Paises)
