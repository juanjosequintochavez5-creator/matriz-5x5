# Crear matriz 5x5 inicializada en ceros
matriz = [[0 for _ in range(5)] for _ in range(5)]

# Ingreso de valores con bucles anidados
for fila in range(5):
    for columna in range(5):
        valor = int(input(f"Ingrese valor para posición [{fila}][{columna}]: "))
        matriz[fila][columna] = valor

# Mostrar la matriz formateada
print("\n Matriz ingresada:")
for fila in range(5):
    for columna in range(5):
        print(f"{matriz[fila][columna]:>4}", end="")
    print()