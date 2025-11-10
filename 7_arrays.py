"""
MANEJO DE ARRAYS (LISTAS) EN PYTHON
====================================

En Python, los arrays se llaman "listas" (lists) y son estructuras de datos
muy versátiles que pueden contener elementos de diferentes tipos.

Características:
- Ordenadas: mantienen el orden de inserción
- Mutables: se pueden modificar después de crearlas
- Dinámicas: pueden crecer o decrecer en tamaño
- Permiten duplicados: pueden tener elementos repetidos
- Indexadas: se accede a los elementos por su posición (índice)
"""

# ============================================
# 1. CREAR LISTAS
# ============================================

print("=== CREAR LISTAS ===")

# Lista vacía
lista_vacia = []
print(f"Lista vacía: {lista_vacia}")

# Lista con elementos
numeros = [1, 2, 3, 4, 5]
print(f"Números: {numeros}")

# Lista con diferentes tipos de datos
mixta = [1, "texto", 3.14, True, None]
print(f"Lista mixta: {mixta}")

# Lista usando el constructor list()
letras = list("Python")
print(f"Letras: {letras}")

# Lista con elementos repetidos
repetidos = [0] * 5  # Crea [0, 0, 0, 0, 0]
print(f"Repetidos: {repetidos}")

# ============================================
# 2. ACCEDER A ELEMENTOS
# ============================================

print("\n=== ACCEDER A ELEMENTOS ===")

frutas = ["manzana", "pera", "naranja", "uva", "fresa"]

# Acceso por índice positivo (desde el inicio)
print(f"Primera fruta (índice 0): {frutas[0]}")
print(f"Tercera fruta (índice 2): {frutas[2]}")

# Acceso por índice negativo (desde el final)
print(f"Última fruta (índice -1): {frutas[-1]}")
print(f"Penúltima fruta (índice -2): {frutas[-2]}")

# Obtener la longitud de la lista
print(f"Total de frutas: {len(frutas)}")

# ============================================
# 3. SLICING (REBANADO)
# ============================================

print("\n=== SLICING (REBANADO) ===")

numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Sintaxis: lista[inicio:fin:paso]
# inicio: incluido, fin: excluido

print(f"Lista completa: {numeros}")
print(f"Primeros 3 elementos [0:3]: {numeros[0:3]}")
print(f"Del índice 2 al 5 [2:6]: {numeros[2:6]}")
print(f"Desde el índice 5 [5:]: {numeros[5:]}")
print(f"Hasta el índice 5 [:5]: {numeros[:5]}")
print(f"Últimos 3 elementos [-3:]: {numeros[-3:]}")
print(f"Cada 2 elementos [::2]: {numeros[::2]}")
print(f"Lista invertida [::-1]: {numeros[::-1]}")

# ============================================
# 4. MODIFICAR ELEMENTOS
# ============================================

print("\n=== MODIFICAR ELEMENTOS ===")

colores = ["rojo", "verde", "azul"]
print(f"Colores originales: {colores}")

# Modificar un elemento
colores[1] = "amarillo"
print(f"Después de cambiar índice 1: {colores}")

# Modificar múltiples elementos con slicing
colores[0:2] = ["naranja", "morado"]
print(f"Después de cambiar [0:2]: {colores}")

# ============================================
# 5. AGREGAR ELEMENTOS
# ============================================

print("\n=== AGREGAR ELEMENTOS ===")

animales = ["perro", "gato"]
print(f"Lista inicial: {animales}")

# append(): agrega un elemento al final
animales.append("conejo")
print(f"Después de append('conejo'): {animales}")

# insert(): inserta un elemento en una posición específica
animales.insert(1, "loro")  # Inserta en índice 1
print(f"Después de insert(1, 'loro'): {animales}")

# extend(): agrega múltiples elementos al final
animales.extend(["pez", "hamster"])
print(f"Después de extend(['pez', 'hamster']): {animales}")

# Concatenación con + (crea una nueva lista)
mas_animales = animales + ["tortuga", "serpiente"]
print(f"Concatenación con +: {mas_animales}")

# ============================================
# 6. ELIMINAR ELEMENTOS
# ============================================

print("\n=== ELIMINAR ELEMENTOS ===")

numeros = [10, 20, 30, 40, 50, 60, 70]
print(f"Lista original: {numeros}")

# remove(): elimina la primera ocurrencia de un valor
numeros_copia = numeros.copy()
numeros_copia.remove(30)
print(f"Después de remove(30): {numeros_copia}")

# pop(): elimina y retorna el elemento en un índice (por defecto el último)
numeros_copia = numeros.copy()
elemento_eliminado = numeros_copia.pop()
print(f"Después de pop(): {numeros_copia}, elemento eliminado: {elemento_eliminado}")

numeros_copia = numeros.copy()
elemento_eliminado = numeros_copia.pop(2)  # Elimina índice 2
print(f"Después de pop(2): {numeros_copia}, elemento eliminado: {elemento_eliminado}")

# del: elimina elementos por índice o slicing
numeros_copia = numeros.copy()
del numeros_copia[1]
print(f"Después de del índice 1: {numeros_copia}")

# clear(): elimina todos los elementos
numeros_copia = numeros.copy()
numeros_copia.clear()
print(f"Después de clear(): {numeros_copia}")

# ============================================
# 7. BUSCAR ELEMENTOS
# ============================================

print("\n=== BUSCAR ELEMENTOS ===")

frutas = ["manzana", "pera", "naranja", "pera", "uva"]

# in: verificar si un elemento existe
print(f"¿'pera' está en la lista?: {'pera' in frutas}")
print(f"¿'kiwi' está en la lista?: {'kiwi' in frutas}")

# index(): obtener el índice de la primera ocurrencia
indice_pera = frutas.index("pera")
print(f"Índice de 'pera': {indice_pera}")

# Buscar desde una posición específica
indice_segunda_pera = frutas.index("pera", 2)  # Buscar desde índice 2
print(f"Índice de la segunda 'pera': {indice_segunda_pera}")

# count(): contar ocurrencias de un elemento
veces_pera = frutas.count("pera")
print(f"'pera' aparece {veces_pera} veces")

# ============================================
# 8. ORDENAR LISTAS
# ============================================

print("\n=== ORDENAR LISTAS ===")

numeros = [5, 2, 8, 1, 9, 3]
print(f"Lista original: {numeros}")

# sort(): ordena la lista in-place (modifica la lista original)
numeros_copia = numeros.copy()
numeros_copia.sort()
print(f"Después de sort(): {numeros_copia}")

# sort() descendente
numeros_copia = numeros.copy()
numeros_copia.sort(reverse=True)
print(f"Después de sort(reverse=True): {numeros_copia}")

# sorted(): retorna una nueva lista ordenada (no modifica la original)
numeros_ordenados = sorted(numeros)
print(f"sorted(numeros): {numeros_ordenados}")
print(f"Lista original sin cambios: {numeros}")

# reverse(): invierte la lista
numeros_copia = numeros.copy()
numeros_copia.reverse()
print(f"Después de reverse(): {numeros_copia}")

# Ordenar strings
palabras = ["python", "java", "c++", "javascript"]
palabras_ordenadas = sorted(palabras)
print(f"Palabras ordenadas: {palabras_ordenadas}")

# ============================================
# 9. COPIAR LISTAS
# ============================================

print("\n=== COPIAR LISTAS ===")

original = [1, 2, 3, 4, 5]

# Copia superficial con copy()
copia1 = original.copy()
copia1[0] = 100
print(f"Original: {original}")
print(f"Copia con copy(): {copia1}")

# Copia con slicing
copia2 = original[:]
print(f"Copia con slicing: {copia2}")

# Copia con list()
copia3 = list(original)
print(f"Copia con list(): {copia3}")

# ADVERTENCIA: Asignación NO crea copia
referencia = original
referencia[0] = 999
print(f"Original después de modificar referencia: {original}")
print(f"Referencia: {referencia}")

# ============================================
# 10. LISTAS ANIDADAS (MATRICES)
# ============================================

print("\n=== LISTAS ANIDADAS (MATRICES) ===")

# Matriz 3x3
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Matriz:")
for fila in matriz:
    print(f"  {fila}")

# Acceder a elementos
print(f"\nElemento [0][0]: {matriz[0][0]}")
print(f"Elemento [1][2]: {matriz[1][2]}")
print(f"Elemento [2][1]: {matriz[2][1]}")

# Modificar elemento
matriz[1][1] = 50
print(f"\nDespués de modificar [1][1] a 50:")
for fila in matriz:
    print(f"  {fila}")

# ============================================
# 11. LIST COMPREHENSION
# ============================================

print("\n=== LIST COMPREHENSION ===")

# Crear lista de cuadrados
cuadrados = [x**2 for x in range(1, 6)]
print(f"Cuadrados: {cuadrados}")

# Con condición: solo números pares
pares = [x for x in range(1, 11) if x % 2 == 0]
print(f"Números pares: {pares}")

# Transformar strings
palabras = ["hola", "mundo", "python"]
mayusculas = [palabra.upper() for palabra in palabras]
print(f"En mayúsculas: {mayusculas}")

# List comprehension anidada (matriz)
matriz_identidad = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
print("Matriz identidad:")
for fila in matriz_identidad:
    print(f"  {fila}")

# ============================================
# 12. MÉTODOS ÚTILES
# ============================================

print("\n=== MÉTODOS ÚTILES ===")

numeros = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]

print(f"Lista: {numeros}")
print(f"sum(): suma de elementos = {sum(numeros)}")
print(f"min(): valor mínimo = {min(numeros)}")
print(f"max(): valor máximo = {max(numeros)}")
print(f"len(): cantidad de elementos = {len(numeros)}")

# all(): todos los elementos son True
print(f"all([True, True, True]): {all([True, True, True])}")
print(f"all([True, False, True]): {all([True, False, True])}")

# any(): al menos un elemento es True
print(f"any([False, False, True]): {any([False, False, True])}")
print(f"any([False, False, False]): {any([False, False, False])}")

# ============================================
# 13. EJEMPLO PRÁCTICO: GESTIÓN DE CALIFICACIONES
# ============================================

print("\n=== EJEMPLO PRÁCTICO: GESTIÓN DE CALIFICACIONES ===")

# Calificaciones de un estudiante
calificaciones = [85, 92, 78, 90, 88, 95, 87]

print("Calificaciones del estudiante:")
for i, nota in enumerate(calificaciones, start=1):
    print(f"  Examen {i}: {nota}")

# Estadísticas
promedio = sum(calificaciones) / len(calificaciones)
nota_maxima = max(calificaciones)
nota_minima = min(calificaciones)
calificaciones_ordenadas = sorted(calificaciones, reverse=True)

print(f"\nEstadísticas:")
print(f"  Promedio: {promedio:.2f}")
print(f"  Nota más alta: {nota_maxima}")
print(f"  Nota más baja: {nota_minima}")
print(f"  Calificaciones ordenadas: {calificaciones_ordenadas}")

# Calificaciones aprobatorias (>= 80)
aprobadas = [nota for nota in calificaciones if nota >= 80]
print(f"  Calificaciones >= 80: {aprobadas} ({len(aprobadas)}/{len(calificaciones)})")

# ============================================
# 14. EJEMPLO PRÁCTICO: INVENTARIO
# ============================================

print("\n=== EJEMPLO PRÁCTICO: INVENTARIO ===")

# Lista de productos (cada producto es una lista)
inventario = [
    ["Laptop", 1200, 5],
    ["Mouse", 25, 50],
    ["Teclado", 75, 30],
    ["Monitor", 300, 15],
    ["Webcam", 80, 20]
]

print("Inventario de productos:")
print(f"{'Producto':<15} {'Precio':<10} {'Stock':<10}")
print("-" * 35)

valor_total_inventario = 0

for producto in inventario:
    nombre, precio, stock = producto
    valor_producto = precio * stock
    valor_total_inventario += valor_producto
    print(f"{nombre:<15} ${precio:<9} {stock:<10}")

print("-" * 35)
print(f"Valor total del inventario: ${valor_total_inventario:,}")

# Productos con bajo stock (< 20 unidades)
bajo_stock = [p[0] for p in inventario if p[2] < 20]
print(f"\nProductos con bajo stock: {bajo_stock}")

# Producto más caro
producto_mas_caro = max(inventario, key=lambda p: p[1])
print(f"Producto más caro: {producto_mas_caro[0]} (${producto_mas_caro[1]})")

# ============================================
# BUENAS PRÁCTICAS
# ============================================

print("\n=== BUENAS PRÁCTICAS ===")
print("1. Usa nombres descriptivos para las listas (plural): 'estudiantes', 'productos'")
print("2. Usa list comprehension para operaciones simples (más eficiente)")
print("3. Evita modificar una lista mientras la iteras")
print("4. Usa copy() para crear copias independientes")
print("5. Aprovecha los métodos integrados: sort(), reverse(), etc.")
print("6. Para grandes volúmenes de datos, considera usar numpy arrays")
print("7. Usa enumerate() cuando necesites índice y valor juntos")
print("8. Recuerda que los índices empiezan en 0")
print("9. Usa índices negativos para acceder desde el final")
print("10. Verifica que el índice exista antes de acceder (usa len())")

