"""
CICLO DO-WHILE EN PYTHON
=========================

Python NO tiene una estructura do-while nativa como otros lenguajes.
Sin embargo, podemos simularla usando while True con break, o mediante
patrones específicos que garanticen al menos una ejecución.

Diferencia con while:
- while: evalúa la condición ANTES de ejecutar el código
- do-while: ejecuta el código AL MENOS UNA VEZ, luego evalúa la condición

En lenguajes con do-while:
    do {
        // código
    } while (condicion);
"""

# ============================================
# 1. SIMULACIÓN BÁSICA CON WHILE TRUE
# ============================================

print("=== SIMULACIÓN BÁSICA DO-WHILE ===")

# Patrón más común para simular do-while
contador = 0

while True:
    # Este código se ejecuta AL MENOS UNA VEZ
    print(f"  Iteración: {contador}")
    contador += 1
    
    # Condición de salida al FINAL (como en do-while)
    if contador >= 5:
        break

print(f"Fin del ciclo. Contador: {contador}")

# ============================================
# 2. COMPARACIÓN: WHILE VS DO-WHILE
# ============================================

print("\n=== COMPARACIÓN: WHILE VS DO-WHILE ===")

# WHILE tradicional: NO se ejecuta si la condición es falsa desde el inicio
print("While tradicional (condición falsa desde el inicio):")
contador_while = 10
while contador_while < 5:
    print(f"  Esto NO se imprimirá porque {contador_while} no es menor que 5")
    contador_while += 1
print(f"  Contador final: {contador_while} (sin cambios)")

# DO-WHILE simulado: SÍ se ejecuta al menos una vez
print("\nDo-While simulado (condición falsa desde el inicio):")
contador_do_while = 10
while True:
    print(f"  Esto SÍ se imprime una vez, aunque {contador_do_while} no sea menor que 5")
    contador_do_while += 1
    
    if not (contador_do_while < 5):  # Condición evaluada al final
        break
print(f"  Contador final: {contador_do_while}")

# ============================================
# 3. SIMULACIÓN CON VARIABLE BANDERA
# ============================================

print("\n=== SIMULACIÓN CON VARIABLE BANDERA ===")

# Usar una variable bandera para garantizar la primera ejecución
primera_vez = True
numero = 0

while primera_vez or numero < 5:
    print(f"  Número: {numero}")
    numero += 1
    primera_vez = False  # Después de la primera vez, depende de la condición

print(f"Fin del ciclo. Número final: {numero}")

# ============================================
# 4. PATRÓN CON FUNCIÓN
# ============================================

print("\n=== PATRÓN CON FUNCIÓN ===")

def procesar_dato(valor):
    """Procesa un dato y retorna si debe continuar"""
    print(f"  Procesando: {valor}")
    return valor < 3

# Garantizar al menos una ejecución
dato = 0
continuar = True

while continuar:
    dato += 1
    continuar = procesar_dato(dato)

print(f"Procesamiento finalizado. Último dato: {dato}")

# ============================================
# 5. EJEMPLO: MENÚ INTERACTIVO
# ============================================

print("\n=== EJEMPLO: MENÚ INTERACTIVO ===")

# Simulamos un menú que debe mostrarse al menos una vez
opcion = 0
menu_activo = True

# Simulamos las opciones que el usuario elegiría
opciones_simuladas = [1, 2, 3, 4]
indice_opcion = 0

while menu_activo:
    # El menú se muestra siempre al menos una vez
    print("\n" + "=" * 30)
    print("      MENÚ PRINCIPAL")
    print("=" * 30)
    print("1. Ver productos")
    print("2. Agregar al carrito")
    print("3. Ver carrito")
    print("4. Salir")
    print("=" * 30)
    
    # Simulamos la entrada del usuario
    if indice_opcion < len(opciones_simuladas):
        opcion = opciones_simuladas[indice_opcion]
        indice_opcion += 1
    else:
        opcion = 4  # Salir si se acaban las opciones simuladas
    
    print(f"Opción seleccionada: {opcion}")
    
    if opcion == 1:
        print("→ Mostrando productos...")
    elif opcion == 2:
        print("→ Agregando producto al carrito...")
    elif opcion == 3:
        print("→ Mostrando carrito...")
    elif opcion == 4:
        print("→ Saliendo del sistema...")
        menu_activo = False  # Terminar el ciclo
    else:
        print("→ Opción inválida")
    
    # Condición de salida se evalúa al final (característica de do-while)
    if not menu_activo:
        break

print("\n¡Hasta pronto!")

# ============================================
# 6. EJEMPLO: VALIDACIÓN DE ENTRADA
# ============================================

print("\n=== EJEMPLO: VALIDACIÓN DE ENTRADA ===")

# Validar entrada hasta que sea correcta (debe intentar al menos una vez)
entrada_valida = False
intentos = 0

# Simulamos entradas del usuario
entradas_simuladas = [150, -5, 25]
indice_entrada = 0

while True:
    intentos += 1
    
    # Simulamos entrada del usuario
    if indice_entrada < len(entradas_simuladas):
        edad = entradas_simuladas[indice_entrada]
        indice_entrada += 1
    else:
        break
    
    print(f"\nIntento {intentos}")
    print(f"Edad ingresada: {edad}")
    
    # Validar la entrada
    if 0 < edad < 120:
        entrada_valida = True
        print(f"✓ Edad válida: {edad} años")
        break  # Salir del ciclo
    else:
        print(f"✗ Edad inválida. Debe estar entre 1 y 119")
    
    # Si se agotan los intentos simulados
    if indice_entrada >= len(entradas_simuladas):
        print("No hay más intentos simulados")
        break

# ============================================
# 7. EJEMPLO: JUEGO CON REINICIO
# ============================================

print("\n=== EJEMPLO: JUEGO CON REINICIO ===")

partidas_jugadas = 0

# Simulamos si el jugador quiere jugar de nuevo
jugar_de_nuevo = ['s', 's', 'n']  # s = sí, n = no
indice_juego = 0

while True:
    partidas_jugadas += 1
    print(f"\n=== PARTIDA {partidas_jugadas} ===")
    print("Jugando...")
    print("¡Has ganado! 🏆")
    
    # Preguntar si quiere jugar de nuevo
    if indice_juego < len(jugar_de_nuevo):
        respuesta = jugar_de_nuevo[indice_juego]
        indice_juego += 1
        print(f"¿Jugar de nuevo? (s/n): {respuesta}")
        
        if respuesta.lower() != 's':
            break
    else:
        break

print(f"\nTotal de partidas jugadas: {partidas_jugadas}")
print("¡Gracias por jugar!")

# ============================================
# 8. EJEMPLO: PROCESAMIENTO DE DATOS
# ============================================

print("\n=== EJEMPLO: PROCESAMIENTO DE DATOS ===")

# Procesar datos hasta que se encuentre un valor centinela
print("Procesando valores hasta encontrar -1:")

valores = [10, 20, 30, 40, -1, 50, 60]  # -1 es el centinela
indice_valor = 0
suma = 0
cantidad = 0

while True:
    # Obtener siguiente valor
    if indice_valor < len(valores):
        valor = valores[indice_valor]
        indice_valor += 1
    else:
        break
    
    print(f"  Valor leído: {valor}")
    
    # Verificar condición de salida (valor centinela)
    if valor == -1:
        print("  → Centinela encontrado. Finalizando...")
        break
    
    # Procesar el valor
    suma += valor
    cantidad += 1

if cantidad > 0:
    promedio = suma / cantidad
    print(f"\nResultados:")
    print(f"  Valores procesados: {cantidad}")
    print(f"  Suma total: {suma}")
    print(f"  Promedio: {promedio:.2f}")

# ============================================
# 9. EJEMPLO: RETRY CON LÍMITE
# ============================================

print("\n=== EJEMPLO: RETRY CON LÍMITE ===")

# Intentar una operación con reintentos (debe intentar al menos una vez)
MAX_REINTENTOS = 3
reintentos = 0
exito = False

# Simulamos intentos: primeros 2 fallan, el 3ro tiene éxito
resultados_simulados = [False, False, True]

while True:
    reintentos += 1
    print(f"\nIntento {reintentos} de {MAX_REINTENTOS}")
    print("Intentando conectar al servidor...")
    
    # Simular intento de conexión
    if reintentos <= len(resultados_simulados):
        exito = resultados_simulados[reintentos - 1]
    
    if exito:
        print("✓ Conexión exitosa")
        break
    else:
        print("✗ Conexión fallida")
    
    # Verificar si se alcanzó el límite
    if reintentos >= MAX_REINTENTOS:
        print(f"\n⚠ Número máximo de reintentos alcanzado ({MAX_REINTENTOS})")
        break
    
    print("Reintentando...")

if not exito:
    print("❌ No se pudo establecer la conexión")

# ============================================
# 10. PATRÓN AVANZADO: DO-WHILE CON CONDICIÓN COMPLEJA
# ============================================

print("\n=== PATRÓN AVANZADO ===")

# Procesar mientras haya datos Y no se alcance un límite
datos = [5, 10, 15, 20, 25, 30]
indice = 0
suma_acumulada = 0
limite_suma = 50

print(f"Sumando datos hasta alcanzar o superar {limite_suma}:")

while True:
    # Código que se ejecuta al menos una vez
    if indice < len(datos):
        valor = datos[indice]
        suma_acumulada += valor
        print(f"  Dato[{indice}]: {valor}, Suma acumulada: {suma_acumulada}")
        indice += 1
    else:
        print("  No hay más datos")
        break
    
    # Condiciones de salida (evaluadas al final)
    if suma_acumulada >= limite_suma:
        print(f"  ¡Límite de {limite_suma} alcanzado!")
        break

print(f"\nSuma final: {suma_acumulada}")
print(f"Datos procesados: {indice}")

# ============================================
# COMPARACIÓN DE PATRONES
# ============================================

print("\n=== COMPARACIÓN DE PATRONES ===")

print("""
PATRÓN 1 - While True con Break (más común):
    while True:
        # código
        if condicion_salida:
            break

PATRÓN 2 - Variable bandera:
    primera_vez = True
    while primera_vez or condicion:
        primera_vez = False
        # código

PATRÓN 3 - Ejecutar antes del while:
    # código (se ejecuta una vez)
    while condicion:
        # código (se repite)

RECOMENDACIÓN:
- Usa PATRÓN 1 cuando necesites garantizar al menos una ejecución
- Es el más cercano al comportamiento de do-while
- Es más legible y explícito
""")

# ============================================
# BUENAS PRÁCTICAS
# ============================================

print("\n=== BUENAS PRÁCTICAS ===")
print("1. Usa while True con break para simular do-while")
print("2. Asegúrate de tener una condición de salida clara")
print("3. Comenta el código para indicar que es un patrón do-while")
print("4. Usa este patrón cuando realmente necesites ejecución garantizada")
print("5. Para menús y validaciones es muy útil")
print("6. Evita ciclos infinitos con condiciones de break bien definidas")
print("7. Considera si realmente necesitas do-while o un while normal")

