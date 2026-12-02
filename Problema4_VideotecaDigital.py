
# Nombre estudiante: Daniela Vargas Pinzon
# Grupo: 213022A_2204
# Tutor: Luis Fernando Muñoz Pantoja
# Programa: Ingeniería en Inteligencia Artificial y Ciencia de Datos
# Código fuente: autoría propia

# Matriz con la información de las películas
# [Título, Año de lanzamiento, Calificación, Género]

peliculas = [
    ["Interestelar", 2014, 8.7, "Ciencia ficción"],
    ["Dune", 2021, 8.0, "Ciencia ficción"],
    ["Oppenheimer", 2023, 8.9, "Drama"],
    ["Barbie", 2023, 7.0, "Comedia"],
    ["Avatar: El camino del agua", 2022, 7.6, "Ciencia ficción"],
    ["Spider-Man: Cruzando el multiverso", 2023, 8.6, "Animación"],
    ["El gato con botas: El último deseo", 2022, 7.8, "Animación"]
]

# Criterios de popularidad y actualidad
calificacion_minima = 8.0
ano_minimo = 2020

# Función para contar las películas que cumplen ambos criterios
def contar_peliculas(matriz, calificacion, ano):
    contador = 0

    for pelicula in matriz:
        if pelicula[2] >= calificacion and pelicula[1] >= ano:
            contador += 1

    return contador

# Llamado de la función
total = contar_peliculas(
    peliculas,
    calificacion_minima,
    ano_minimo
)

# Mostrar el resultado
print("===================================")
print("       INFORME DE VIDEOTECA")
print("===================================")
print("Calificación mínima:", calificacion_minima)
print("Año mínimo:", ano_minimo)
print("-----------------------------------")
print("Total de películas que cumplen")
print("ambos criterios:", total)
print("===================================")
