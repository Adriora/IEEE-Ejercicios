
def pedir_entero(mensaje, minimo, maximo):
    while True:
        try:
            valor = int(input(mensaje))
            if minimo <= valor <= maximo:
                return valor
            else:
                print(f"Debe estar entre {minimo} y {maximo}.")
        except ValueError:
            print("Entrada inválida. Debe ser un número entero.")

def pedir_datos_integrante():
    while True:
        entrada = input("Ingrese nombre y altura separados por un espacio: ")
        partes = entrada.strip().split()
        if len(partes) != 2:
            print("Debe ingresar exactamente un nombre y una altura.")
            continue

        nombre, altura_str = partes
        if not (1 <= len(nombre) <= 10):
            print("El nombre debe tener entre 1 y 10 caracteres.")
            continue
        if not altura_str.isdigit():
            print("La altura debe ser un número entero.")
            continue

        altura = int(altura_str)
        if not (120 <= altura <= 250):
            print("La altura debe estar entre 120 y 250.")
            continue

        return nombre, altura

# Inicio del programa
n = pedir_entero("Ingrese el número de integrantes (1-1000): ", 1, 1000)
datos = []

for _ in range(n):
    nombre, altura = pedir_datos_integrante()
    datos.append((nombre, altura))

# Ordenar por altura
datos.sort(key=lambda x: x[1])

from collections import defaultdict

# Agrupar por altura
grupos = defaultdict(list)
for nombre, altura in datos:
    grupos[altura].append(nombre)

# Imprimir resultado
posicion = 1
for altura in sorted(grupos):
    nombres_ordenados = sorted(grupos[altura])
    cantidad = len(nombres_ordenados)
    print(' '.join(nombres_ordenados), posicion, posicion + cantidad - 1)
    posicion += cantidad

