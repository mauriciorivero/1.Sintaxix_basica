"""
CICLO FOR EN PYTHON
===================

El ciclo for se usa para iterar sobre secuencias (listas, tuplas, diccionarios, strings, etc.)
o para repetir un bloque de código un número específico de veces.

Sintaxis básica:
    for variable in secuencia:
        # código a repetir
"""

# ============================================
# 1. FOR CON RANGE() - RANGO DE NÚMEROS
# ============================================

print("=== FOR CON RANGE ===")

# range(n): genera números del 0 al n-1
print("Números del 0 al 4:")
for i in range(5):
    print(f"  {i}")

# range(inicio, fin): genera números desde inicio hasta fin-1
print("\nNúmeros del 5 al 10:")
for i in range(5, 11):
    print(f"  {i}")

# range(inicio, fin, paso): genera números con un incremento personalizado
print("\nNúmeros pares del 0 al 10:")
for i in range(0, 11, 2):
    print(f"  {i}")

# Rango descendente (paso negativo)
print("\nCuenta regresiva del 10 al 1:")
for i in range(10, 0, -1):
    print(f"  {i}")
print("  ¡Despegue! 🚀")

# ============================================
# 2. FOR CON LISTAS
# ============================================

print("\n=== FOR CON LISTAS ===")

# Iterar sobre elementos de una lista
frutas = ["manzana", "pera", "naranja", "uva", "fresa"]

print("Frutas disponibles:")
for fruta in frutas:
    print(f"  • {fruta}")

# Iterar con índice usando enumerate()
print("\nFrutas con índice:")
for indice, fruta in enumerate(frutas):
    print(f"  {indice + 1}. {fruta}")

# Iterar desde un índice específico
print("\nFrutas desde la posición 2:")
for indice, fruta in enumerate(frutas, start=2):
    print(f"  Posición {indice}: {fruta}")

# ============================================
# 3. FOR CON STRINGS (CADENAS)
# ============================================

print("\n=== FOR CON STRINGS ===")

palabra = "Python"

print(f"Letras de '{palabra}':")
for letra in palabra:
    print(f"  {letra}")

# Contar vocales en una cadena
texto = "Aprendiendo Python es divertido"
vocales = "aeiouAEIOU"
contador_vocales = 0

for caracter in texto:
    if caracter in vocales:
        contador_vocales += 1

print(f"\nTexto: '{texto}'")
print(f"Número de vocales: {contador_vocales}")

# ============================================
# 4. FOR CON DICCIONARIOS
# ============================================

print("\n=== FOR CON DICCIONARIOS ===")

estudiante = {
    "nombre": "Ana García",
    "edad": 20,
    "carrera": "Ingeniería de Software",
    "promedio": 9.2
}

# Iterar sobre las claves
print("Claves del diccionario:")
for clave in estudiante.keys():
    print(f"  • {clave}")

# Iterar sobre los valores
print("\nValores del diccionario:")
for valor in estudiante.values():
    print(f"  • {valor}")

# Iterar sobre clave-valor (más común)
print("\nInformación del estudiante:")
for clave, valor in estudiante.items():
    print(f"  {clave}: {valor}")

# ============================================
# 5. FOR ANIDADOS (NESTED LOOPS)
# ============================================

print("\n=== FOR ANIDADOS ===")

# Tabla de multiplicar del 1 al 5
print("Tablas de multiplicar:")
for i in range(1, 6):
    print(f"\nTabla del {i}:")
    for j in range(1, 11):
        resultado = i * j
        print(f"  {i} × {j} = {resultado}")

# Matriz (lista de listas)
print("\n\nRecorriendo una matriz:")
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for fila in matriz:
    for elemento in fila:
        print(f"{elemento:3}", end="")  # :3 = ancho de 3 caracteres
    print()  # Nueva línea después de cada fila

# ============================================
# 6. BREAK - ROMPER EL CICLO
# ============================================

print("\n=== BREAK - ROMPER EL CICLO ===")

# Break detiene el ciclo completamente
print("Buscar el número 7:")
numeros = [1, 3, 5, 7, 9, 11, 13]

for num in numeros:
    print(f"  Revisando: {num}")
    if num == 7:
        print("  ¡Encontrado! Deteniendo búsqueda.")
        break  # Sale del ciclo inmediatamente
else:
    # Este bloque se ejecuta si el ciclo termina normalmente (sin break)
    print("  Número no encontrado")

# ============================================
# 7. CONTINUE - SALTAR ITERACIÓN
# ============================================

print("\n=== CONTINUE - SALTAR ITERACIÓN ===")

# Continue salta a la siguiente iteración
print("Imprimir solo números impares del 1 al 10:")
for i in range(1, 11):
    if i % 2 == 0:  # Si es par
        continue  # Salta al siguiente número
    print(f"  {i}")

# ============================================
# 8. LIST COMPREHENSION (FOR EN UNA LÍNEA)
# ============================================

print("\n=== LIST COMPREHENSION ===")

# Crear una lista usando for en una línea
# Sintaxis: [expresion for variable in secuencia]

# Cuadrados de números del 1 al 10
cuadrados = [x**2 for x in range(1, 11)]
print(f"Cuadrados: {cuadrados}")

# Con condición: solo números pares
pares = [x for x in range(1, 21) if x % 2 == 0]
print(f"Números pares del 1 al 20: {pares}")

# Convertir a mayúsculas
palabras = ["hola", "mundo", "python"]
mayusculas = [palabra.upper() for palabra in palabras]
print(f"En mayúsculas: {mayusculas}")

# ============================================
# 9. ITERAR MÚLTIPLES LISTAS CON ZIP()
# ============================================

print("\n=== ZIP - ITERAR MÚLTIPLES LISTAS ===")

# zip() combina múltiples secuencias
nombres = ["Ana", "Juan", "María", "Pedro"]
edades = [25, 30, 28, 35]
ciudades = ["Madrid", "Barcelona", "Valencia", "Sevilla"]

print("Información de personas:")
for nombre, edad, ciudad in zip(nombres, edades, ciudades):
    print(f"  {nombre}, {edad} años, vive en {ciudad}")

# ============================================
# 10. EJEMPLO PRÁCTICO: ANÁLISIS DE VENTAS
# ============================================

print("\n=== EJEMPLO PRÁCTICO: ANÁLISIS DE VENTAS ===")

# Lista de ventas por día de la semana
ventas = {
    "Lunes": 1500,
    "Martes": 2300,
    "Miércoles": 1800,
    "Jueves": 2100,
    "Viernes": 3200,
    "Sábado": 4500,
    "Domingo": 3800
}

print("Reporte de Ventas Semanal")
print("=" * 40)

total_ventas = 0
mejor_dia = ""
mejor_venta = 0

# Procesar cada día
for dia, venta in ventas.items():
    total_ventas += venta
    print(f"{dia:12} : ${venta:,}")
    
    # Encontrar el mejor día
    if venta > mejor_venta:
        mejor_venta = venta
        mejor_dia = dia

# Calcular promedio
promedio = total_ventas / len(ventas)

print("=" * 40)
print(f"Total semanal : ${total_ventas:,}")
print(f"Promedio diario: ${promedio:,.2f}")
print(f"Mejor día: {mejor_dia} (${mejor_venta:,})")

# Días con ventas por encima del promedio
print("\nDías con ventas sobre el promedio:")
for dia, venta in ventas.items():
    if venta > promedio:
        porcentaje = ((venta - promedio) / promedio) * 100
        print(f"  • {dia}: ${venta:,} (+{porcentaje:.1f}%)")

# ============================================
# 11. EJEMPLO: GENERAR PATRONES
# ============================================

print("\n=== EJEMPLO: GENERAR PATRONES ===")

# Pirámide de asteriscos
print("Pirámide:")
altura = 5
for i in range(1, altura + 1):
    # Espacios antes de los asteriscos
    espacios = " " * (altura - i)
    # Asteriscos (números impares: 1, 3, 5, 7, 9)
    asteriscos = "*" * (2 * i - 1)
    print(espacios + asteriscos)

# ============================================
# BUENAS PRÁCTICAS
# ============================================

print("\n=== BUENAS PRÁCTICAS ===")
print("1. Usa nombres descriptivos para las variables de iteración")
print("2. Prefiere enumerate() cuando necesites el índice y el valor")
print("3. Usa list comprehension para casos simples (más eficiente)")
print("4. Evita modificar la lista mientras iteras sobre ella")
print("5. Usa break para salir del ciclo cuando encuentres lo que buscas")
print("6. Usa continue para saltar iteraciones que no necesitas procesar")
print("7. Limita el número de ciclos anidados (máximo 2-3 niveles)")

