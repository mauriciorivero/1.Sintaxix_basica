"""
CICLO WHILE EN PYTHON
=====================

El ciclo while repite un bloque de código mientras una condición sea verdadera.
Es útil cuando no sabemos cuántas veces se ejecutará el ciclo.

Sintaxis básica:
    while condicion:
        # código a repetir
        # debe haber algo que cambie la condición para evitar ciclos infinitos
"""

# ============================================
# 1. WHILE BÁSICO
# ============================================

print("=== WHILE BÁSICO ===")

# Contador simple
contador = 1

print("Contando del 1 al 5:")
while contador <= 5:
    print(f"  Número: {contador}")
    contador += 1  # Incrementar el contador (IMPORTANTE para evitar ciclo infinito)

print(f"Fin del ciclo. Contador final: {contador}")

# ============================================
# 2. WHILE CON CONDICIÓN COMPLEJA
# ============================================

print("\n=== WHILE CON CONDICIÓN COMPLEJA ===")

# Acumular suma hasta llegar a un límite
suma = 0
numero = 1
limite = 50

print(f"Sumando números hasta llegar a {limite} o más:")
while suma < limite:
    suma += numero
    print(f"  Sumando {numero}, total acumulado: {suma}")
    numero += 1

print(f"Suma final: {suma}")

# ============================================
# 3. WHILE CON BREAK
# ============================================

print("\n=== WHILE CON BREAK ===")

# Buscar un número en una secuencia
numero_buscado = 42
intento = 0
encontrado = False

print(f"Buscando el número {numero_buscado}...")
while True:  # Ciclo infinito controlado con break
    intento += 1
    print(f"  Intento {intento}")
    
    # Simulamos una búsqueda (en este caso, encontramos en el intento 5)
    if intento == 5:
        encontrado = True
        print(f"  ¡Encontrado en el intento {intento}!")
        break  # Sale del ciclo inmediatamente
    
    if intento >= 10:
        print("  Búsqueda agotada sin éxito")
        break

# ============================================
# 4. WHILE CON CONTINUE
# ============================================

print("\n=== WHILE CON CONTINUE ===")

# Imprimir números impares del 1 al 10
numero = 0

print("Números impares del 1 al 10:")
while numero < 10:
    numero += 1
    
    if numero % 2 == 0:  # Si es par
        continue  # Salta al inicio del ciclo (siguiente iteración)
    
    print(f"  {numero}")

# ============================================
# 5. WHILE CON ELSE
# ============================================

print("\n=== WHILE CON ELSE ===")

# El bloque else se ejecuta cuando el ciclo termina normalmente (sin break)
intentos = 0
max_intentos = 3
clave_correcta = "1234"
clave_ingresada = "0000"  # Simulación

print("Sistema de autenticación:")
while intentos < max_intentos:
    intentos += 1
    print(f"  Intento {intentos} de {max_intentos}")
    
    # Simulamos entrada (en este caso nunca coincide)
    if clave_ingresada == clave_correcta:
        print("  ✓ Acceso concedido")
        break
    else:
        print("  ✗ Clave incorrecta")
else:
    # Este bloque se ejecuta si el ciclo no fue interrumpido por break
    print("  Cuenta bloqueada por exceso de intentos")

# ============================================
# 6. WHILE ANIDADO
# ============================================

print("\n=== WHILE ANIDADO ===")

# Tabla de multiplicar usando while anidado
tabla = 1

print("Tablas del 1 al 3:")
while tabla <= 3:
    print(f"\nTabla del {tabla}:")
    multiplicador = 1
    
    while multiplicador <= 5:
        resultado = tabla * multiplicador
        print(f"  {tabla} × {multiplicador} = {resultado}")
        multiplicador += 1
    
    tabla += 1

# ============================================
# 7. WHILE PARA VALIDACIÓN DE ENTRADA
# ============================================

print("\n=== VALIDACIÓN DE ENTRADA ===")

# Simular validación de entrada (sin input real)
# En un programa real, usarías input() para solicitar datos al usuario

edad_valida = False
intentos_restantes = 3

print("Validación de edad:")
while not edad_valida and intentos_restantes > 0:
    # Simulamos entrada del usuario
    edad_simulada = 150  # Valor inválido para demostración
    
    print(f"  Edad ingresada: {edad_simulada}")
    
    if 0 < edad_simulada < 120:
        edad_valida = True
        print(f"  ✓ Edad válida: {edad_simulada} años")
    else:
        intentos_restantes -= 1
        print(f"  ✗ Edad inválida. Intentos restantes: {intentos_restantes}")

if not edad_valida:
    print("  Validación fallida")

# ============================================
# 8. CONTADOR REGRESIVO
# ============================================

print("\n=== CONTADOR REGRESIVO ===")

segundos = 5

print("Inicio del temporizador:")
while segundos > 0:
    print(f"  {segundos}...")
    segundos -= 1  # Decrementar

print("  ¡Tiempo agotado! ⏰")

# ============================================
# 9. WHILE CON OPERADORES LÓGICOS
# ============================================

print("\n=== WHILE CON OPERADORES LÓGICOS ===")

# Generar números mientras cumplan múltiples condiciones
numero = 1
suma_total = 0

print("Sumando números impares menores a 20, hasta que la suma supere 50:")
while numero < 20 and suma_total < 50:
    if numero % 2 != 0:  # Solo números impares
        suma_total += numero
        print(f"  Sumando {numero}, total: {suma_total}")
    numero += 1

print(f"Suma final: {suma_total}")

# ============================================
# 10. EJEMPLO PRÁCTICO: CAJERO AUTOMÁTICO
# ============================================

print("\n=== EJEMPLO PRÁCTICO: CAJERO AUTOMÁTICO ===")

saldo_inicial = 1000
transaccion_numero = 0
continuar = True

print("=" * 40)
print("       CAJERO AUTOMÁTICO")
print("=" * 40)
print(f"Saldo inicial: ${saldo_inicial}\n")

# Simulamos una serie de transacciones
transacciones = [
    ("retiro", 200),
    ("deposito", 500),
    ("retiro", 100),
    ("retiro", 2000),  # Fondos insuficientes
]

transaccion_actual = 0

while continuar and transaccion_actual < len(transacciones):
    transaccion_numero += 1
    tipo, monto = transacciones[transaccion_actual]
    
    print(f"Transacción #{transaccion_numero}")
    print(f"Tipo: {tipo.upper()}")
    print(f"Monto: ${monto}")
    
    if tipo == "retiro":
        if monto <= saldo_inicial:
            saldo_inicial -= monto
            print(f"✓ Retiro exitoso")
        else:
            print(f"✗ Fondos insuficientes")
            print(f"  Saldo disponible: ${saldo_inicial}")
    
    elif tipo == "deposito":
        saldo_inicial += monto
        print(f"✓ Depósito exitoso")
    
    print(f"Saldo actual: ${saldo_inicial}")
    print("-" * 40)
    
    transaccion_actual += 1

print(f"\nSaldo final: ${saldo_inicial}")
print(f"Total de transacciones: {transaccion_numero}")

# ============================================
# 11. EJEMPLO: JUEGO DE ADIVINANZA
# ============================================

print("\n=== EJEMPLO: JUEGO DE ADIVINANZA ===")

numero_secreto = 7
intentos = 0
max_intentos = 5
adivinado = False

# Simulamos intentos del usuario
intentos_simulados = [3, 5, 8, 7]
indice_intento = 0

print(f"Adivina el número entre 1 y 10")
print(f"Tienes {max_intentos} intentos\n")

while intentos < max_intentos and not adivinado:
    intentos += 1
    
    # Simulamos entrada del usuario
    if indice_intento < len(intentos_simulados):
        intento = intentos_simulados[indice_intento]
        indice_intento += 1
    else:
        break
    
    print(f"Intento {intentos}: {intento}")
    
    if intento == numero_secreto:
        adivinado = True
        print(f"¡Correcto! 🎉")
        print(f"Adivinaste en {intentos} intentos")
    elif intento < numero_secreto:
        print(f"  Muy bajo. Intentos restantes: {max_intentos - intentos}")
    else:
        print(f"  Muy alto. Intentos restantes: {max_intentos - intentos}")

if not adivinado:
    print(f"\nGame Over. El número era {numero_secreto}")

# ============================================
# 12. WHILE PARA PROCESAR LISTA
# ============================================

print("\n=== PROCESAR LISTA CON WHILE ===")

# Procesar elementos de una lista uno por uno
tareas = ["Estudiar Python", "Hacer ejercicios", "Revisar código", "Documentar"]
indice = 0

print("Lista de tareas pendientes:")
while indice < len(tareas):
    tarea = tareas[indice]
    print(f"  ✓ Completada: {tarea}")
    indice += 1

print("\n¡Todas las tareas completadas! 🎯")

# ============================================
# 13. ADVERTENCIA: CICLO INFINITO
# ============================================

print("\n=== ADVERTENCIA SOBRE CICLOS INFINITOS ===")

print("""
EJEMPLO DE CICLO INFINITO (NO EJECUTAR):

contador = 0
while contador < 10:
    print(contador)
    # ¡ERROR! Falta incrementar el contador
    # El ciclo nunca terminará

SOLUCIÓN:
contador = 0
while contador < 10:
    print(contador)
    contador += 1  # ← IMPORTANTE: cambiar la condición
""")

# ============================================
# BUENAS PRÁCTICAS
# ============================================

print("\n=== BUENAS PRÁCTICAS ===")
print("1. Asegúrate de que la condición eventualmente sea falsa")
print("2. Inicializa las variables antes del ciclo")
print("3. Actualiza las variables dentro del ciclo")
print("4. Usa break para salir de ciclos infinitos controlados")
print("5. Usa continue con cuidado para evitar confusión")
print("6. Prefiere for cuando sepas cuántas iteraciones necesitas")
print("7. Usa while cuando la condición dependa de eventos o validaciones")
print("8. Evita ciclos infinitos accidentales")
print("9. Usa else con while para acciones cuando el ciclo termina normalmente")

