"""
ESTRUCTURAS CONDICIONALES EN PYTHON
====================================

Las estructuras condicionales permiten que el programa tome decisiones
y ejecute diferentes bloques de código según se cumplan o no ciertas condiciones.

Sintaxis básica:
    if condicion:
        # código si la condición es verdadera
    elif otra_condicion:
        # código si la segunda condición es verdadera
    else:
        # código si ninguna condición es verdadera
"""

# ============================================
# 1. CONDICIONAL SIMPLE (IF)
# ============================================

print("=== CONDICIONAL SIMPLE ===")

edad = 20

# Si la condición es verdadera, ejecuta el bloque indentado
if edad >= 18:
    print(f"Tienes {edad} años, eres mayor de edad")
    print("Puedes votar")

# ============================================
# 2. CONDICIONAL IF-ELSE
# ============================================

print("\n=== CONDICIONAL IF-ELSE ===")

temperatura = 15

# Ejecuta un bloque si es verdadero, otro si es falso
if temperatura > 25:
    print(f"Hace calor ({temperatura}°C)")
    print("Ponte ropa ligera")
else:
    print(f"Hace frío ({temperatura}°C)")
    print("Ponte un abrigo")

# ============================================
# 3. CONDICIONAL IF-ELIF-ELSE
# ============================================

print("\n=== CONDICIONAL IF-ELIF-ELSE ===")

nota = 85

# Múltiples condiciones: se evalúan en orden
if nota >= 90:
    calificacion = "Excelente"
    print(f"Nota: {nota} - {calificacion} ⭐⭐⭐")
elif nota >= 80:
    calificacion = "Muy bien"
    print(f"Nota: {nota} - {calificacion} ⭐⭐")
elif nota >= 70:
    calificacion = "Bien"
    print(f"Nota: {nota} - {calificacion} ⭐")
elif nota >= 60:
    calificacion = "Aprobado"
    print(f"Nota: {nota} - {calificacion}")
else:
    calificacion = "Reprobado"
    print(f"Nota: {nota} - {calificacion} ❌")

# ============================================
# 4. OPERADORES DE COMPARACIÓN
# ============================================

print("\n=== OPERADORES DE COMPARACIÓN ===")

a = 10
b = 20

print(f"a = {a}, b = {b}")
print(f"a == b (igual a): {a == b}")          # False
print(f"a != b (diferente de): {a != b}")      # True
print(f"a > b (mayor que): {a > b}")           # False
print(f"a < b (menor que): {a < b}")           # True
print(f"a >= b (mayor o igual): {a >= b}")     # False
print(f"a <= b (menor o igual): {a <= b}")     # True

# ============================================
# 5. OPERADORES LÓGICOS
# ============================================

print("\n=== OPERADORES LÓGICOS ===")

# AND: ambas condiciones deben ser verdaderas
edad_persona = 25
tiene_licencia = True

if edad_persona >= 18 and tiene_licencia:
    print("✓ Puede conducir (tiene edad y licencia)")
else:
    print("✗ No puede conducir")

# OR: al menos una condición debe ser verdadera
es_fin_semana = True
es_festivo = False

if es_fin_semana or es_festivo:
    print("✓ Es día de descanso")
else:
    print("✗ Es día laboral")

# NOT: invierte el valor booleano
esta_lloviendo = False

if not esta_lloviendo:
    print("✓ Puedes salir sin paraguas")
else:
    print("✗ Necesitas paraguas")

# ============================================
# 6. CONDICIONALES ANIDADOS
# ============================================

print("\n=== CONDICIONALES ANIDADOS ===")

usuario = "admin"
contraseña = "1234"

if usuario == "admin":
    print("Usuario válido")
    # Condicional dentro de otro condicional
    if contraseña == "1234":
        print("✓ Acceso concedido")
        print("Bienvenido al sistema")
    else:
        print("✗ Contraseña incorrecta")
else:
    print("✗ Usuario no encontrado")

# ============================================
# 7. OPERADOR TERNARIO (CONDICIONAL EN UNA LÍNEA)
# ============================================

print("\n=== OPERADOR TERNARIO ===")

edad_usuario = 16

# Sintaxis: valor_si_verdadero if condicion else valor_si_falso
mensaje = "Mayor de edad" if edad_usuario >= 18 else "Menor de edad"
print(f"Edad: {edad_usuario} - {mensaje}")

# Ejemplo con números
num = 7
tipo = "Par" if num % 2 == 0 else "Impar"
print(f"El número {num} es {tipo}")

# ============================================
# 8. CONDICIONALES CON MÚLTIPLES CONDICIONES
# ============================================

print("\n=== MÚLTIPLES CONDICIONES ===")

precio = 150
es_miembro = True
tiene_cupon = False

# Combinando operadores lógicos
if precio > 100 and (es_miembro or tiene_cupon):
    descuento = 0.15
    precio_final = precio * (1 - descuento)
    print(f"Precio original: ${precio}")
    print(f"Descuento: {descuento * 100}%")
    print(f"Precio final: ${precio_final}")
else:
    print(f"Precio: ${precio} (sin descuento)")

# ============================================
# 9. CONDICIONALES CON IN (PERTENENCIA)
# ============================================

print("\n=== OPERADOR IN ===")

# Verificar si un valor está en una secuencia
frutas_disponibles = ["manzana", "pera", "naranja", "uva"]
fruta_buscada = "pera"

if fruta_buscada in frutas_disponibles:
    print(f"✓ Tenemos {fruta_buscada} disponible")
else:
    print(f"✗ No tenemos {fruta_buscada}")

# Verificar si un carácter está en una cadena
email = "usuario@example.com"

if "@" in email and "." in email:
    print(f"✓ {email} parece ser un email válido")
else:
    print(f"✗ {email} no parece ser un email válido")

# ============================================
# 10. EJEMPLO PRÁCTICO: CALCULADORA DE IMC
# ============================================

print("\n=== EJEMPLO PRÁCTICO: CALCULADORA DE IMC ===")

peso = 70  # kilogramos
altura = 1.75  # metros

# Calcular el Índice de Masa Corporal
imc = peso / (altura ** 2)

print(f"Peso: {peso} kg")
print(f"Altura: {altura} m")
print(f"IMC: {imc:.2f}")

# Clasificación según el IMC
if imc < 18.5:
    categoria = "Bajo peso"
    recomendacion = "Consulta con un nutricionista"
elif imc < 25:
    categoria = "Peso normal"
    recomendacion = "¡Mantén tu estilo de vida saludable!"
elif imc < 30:
    categoria = "Sobrepeso"
    recomendacion = "Considera hacer más ejercicio"
else:
    categoria = "Obesidad"
    recomendacion = "Es importante consultar con un médico"

print(f"Categoría: {categoria}")
print(f"Recomendación: {recomendacion}")

# ============================================
# BUENAS PRÁCTICAS
# ============================================

print("\n=== BUENAS PRÁCTICAS ===")
print("1. Mantén las condiciones simples y legibles")
print("2. Usa paréntesis para clarificar operaciones complejas")
print("3. Evita anidar demasiados niveles (máximo 3-4)")
print("4. Considera usar elif en lugar de múltiples if cuando son excluyentes")
print("5. El orden de las condiciones importa (de más específica a más general)")

