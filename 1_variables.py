"""
DECLARACIÓN Y ASIGNACIÓN DE VARIABLES EN PYTHON
================================================

En Python, las variables son contenedores para almacenar datos.
No es necesario declarar el tipo de dato explícitamente, Python lo infiere automáticamente.
"""

# ============================================
# 1. VARIABLES DE TIPO NUMÉRICO
# ============================================

# Enteros (int): números sin decimales
edad = 25
print(f"Edad: {edad}, Tipo: {type(edad)}")

cantidad_productos = 100
print(f"Cantidad de productos: {cantidad_productos}")

# Números negativos
temperatura = -5
print(f"Temperatura: {temperatura}°C")

# Flotantes (float): números con decimales
precio = 19.99
print(f"Precio: ${precio}, Tipo: {type(precio)}")

altura = 1.75
print(f"Altura: {altura} metros")

# Notación científica
numero_grande = 3.5e8  # 3.5 x 10^8 = 350,000,000
print(f"Número grande: {numero_grande}")

# ============================================
# 2. VARIABLES DE TIPO TEXTO
# ============================================

# Cadenas de texto (string): se pueden usar comillas simples o dobles
nombre = "Juan Pérez"
print(f"Nombre: {nombre}, Tipo: {type(nombre)}")

apellido = 'González'
print(f"Apellido: {apellido}")

# Cadenas multilínea: se usan triple comillas
descripcion = """
Este es un texto
que abarca múltiples
líneas.
"""
print(f"Descripción: {descripcion}")

# ============================================
# 3. VARIABLES BOOLEANAS
# ============================================

# Booleanos (bool): solo pueden ser True o False
es_mayor_edad = True
tiene_descuento = False

print(f"¿Es mayor de edad?: {es_mayor_edad}, Tipo: {type(es_mayor_edad)}")
print(f"¿Tiene descuento?: {tiene_descuento}")

# ============================================
# 4. ASIGNACIÓN MÚLTIPLE
# ============================================

# Asignar el mismo valor a múltiples variables
x = y = z = 0
print(f"x={x}, y={y}, z={z}")

# Asignar diferentes valores en una sola línea
a, b, c = 1, 2, 3
print(f"a={a}, b={b}, c={c}")

# Intercambiar valores entre variables (swap)
num1 = 10
num2 = 20
print(f"Antes del swap: num1={num1}, num2={num2}")
num1, num2 = num2, num1  # Intercambio en una sola línea
print(f"Después del swap: num1={num1}, num2={num2}")

# ============================================
# 5. OPERACIONES CON VARIABLES
# ============================================

# Operaciones aritméticas
numero1 = 15
numero2 = 4

suma = numero1 + numero2
resta = numero1 - numero2
multiplicacion = numero1 * numero2
division = numero1 / numero2  # División con decimales
division_entera = numero1 // numero2  # División sin decimales
modulo = numero1 % numero2  # Resto de la división
potencia = numero1 ** numero2  # Elevado a la potencia

print(f"\nOperaciones con {numero1} y {numero2}:")
print(f"Suma: {suma}")
print(f"Resta: {resta}")
print(f"Multiplicación: {multiplicacion}")
print(f"División: {division}")
print(f"División entera: {division_entera}")
print(f"Módulo (resto): {modulo}")
print(f"Potencia: {potencia}")

# ============================================
# 6. CONCATENACIÓN DE CADENAS
# ============================================

nombre_completo = nombre + " " + apellido
print(f"\nNombre completo: {nombre_completo}")

# Concatenación con números (necesita conversión)
mensaje = "Tengo " + str(edad) + " años"
print(mensaje)

# Método recomendado: f-strings (Python 3.6+)
mensaje_mejorado = f"Me llamo {nombre} y tengo {edad} años"
print(mensaje_mejorado)

# ============================================
# 7. CONSTANTES (CONVENCIÓN)
# ============================================

# Python no tiene constantes verdaderas, pero por convención
# se escriben en MAYÚSCULAS para indicar que no deben cambiar
PI = 3.14159
GRAVEDAD = 9.8
MAX_USUARIOS = 100

print(f"\nConstantes:")
print(f"PI: {PI}")
print(f"Gravedad: {GRAVEDAD} m/s²")
print(f"Máximo de usuarios: {MAX_USUARIOS}")

# ============================================
# 8. TIPOS DE DATOS ESPECIALES
# ============================================

# None: representa la ausencia de valor
valor_nulo = None
print(f"\nValor nulo: {valor_nulo}, Tipo: {type(valor_nulo)}")

# Conversión entre tipos (casting)
numero_texto = "123"
numero_convertido = int(numero_texto)  # Convertir texto a entero
print(f"Texto '{numero_texto}' convertido a número: {numero_convertido}")

decimal_texto = "45.67"
decimal_convertido = float(decimal_texto)  # Convertir texto a flotante
print(f"Texto '{decimal_texto}' convertido a decimal: {decimal_convertido}")

numero_a_texto = str(456)  # Convertir número a texto
print(f"Número convertido a texto: '{numero_a_texto}'")

# ============================================
# 9. VERIFICACIÓN DE TIPOS
# ============================================

variable_prueba = 42
print(f"\n¿Es {variable_prueba} un entero? {isinstance(variable_prueba, int)}")
print(f"¿Es {variable_prueba} un texto? {isinstance(variable_prueba, str)}")

# ============================================
# BUENAS PRÁCTICAS
# ============================================
print("\n=== BUENAS PRÁCTICAS ===")
print("1. Usa nombres descriptivos: 'edad_usuario' en vez de 'e'")
print("2. Usa snake_case para variables: 'nombre_completo'")
print("3. Usa MAYÚSCULAS para constantes: 'MAX_INTENTOS'")
print("4. Evita palabras reservadas: 'class', 'if', 'for', etc.")
print("5. Inicializa las variables antes de usarlas")

