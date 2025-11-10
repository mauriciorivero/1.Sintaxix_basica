"""
SWITCH CASE EN PYTHON (MATCH-CASE)
===================================

Python 3.10+ introduce la estructura match-case, similar al switch-case de otros lenguajes.
Para versiones anteriores, se pueden usar diccionarios o if-elif como alternativa.

Sintaxis (Python 3.10+):
    match variable:
        case valor1:
            # código
        case valor2:
            # código
        case _:
            # caso por defecto
"""

import sys

# ============================================
# 1. MATCH-CASE BÁSICO (Python 3.10+)
# ============================================

print("=== MATCH-CASE BÁSICO ===")
print(f"Versión de Python: {sys.version}")

# Verificamos si tenemos Python 3.10 o superior
if sys.version_info >= (3, 10):
    print("\n--- Usando match-case (Python 3.10+) ---")
    
    dia = 3
    
    # Match evalúa la variable y ejecuta el caso correspondiente
    match dia:
        case 1:
            nombre_dia = "Lunes"
        case 2:
            nombre_dia = "Martes"
        case 3:
            nombre_dia = "Miércoles"
        case 4:
            nombre_dia = "Jueves"
        case 5:
            nombre_dia = "Viernes"
        case 6:
            nombre_dia = "Sábado"
        case 7:
            nombre_dia = "Domingo"
        case _:  # Caso por defecto (como 'default' en otros lenguajes)
            nombre_dia = "Día inválido"
    
    print(f"Día {dia}: {nombre_dia}")

# ============================================
# 2. ALTERNATIVA: DICCIONARIOS (Todas las versiones)
# ============================================

print("\n=== ALTERNATIVA: DICCIONARIOS ===")

mes = 5

# Diccionario como reemplazo de switch-case
meses = {
    1: "Enero",
    2: "Febrero",
    3: "Marzo",
    4: "Abril",
    5: "Mayo",
    6: "Junio",
    7: "Julio",
    8: "Agosto",
    9: "Septiembre",
    10: "Octubre",
    11: "Noviembre",
    12: "Diciembre"
}

# get() permite especificar un valor por defecto si la clave no existe
nombre_mes = meses.get(mes, "Mes inválido")
print(f"Mes {mes}: {nombre_mes}")

# ============================================
# 3. ALTERNATIVA: IF-ELIF-ELSE (Todas las versiones)
# ============================================

print("\n=== ALTERNATIVA: IF-ELIF-ELSE ===")

operacion = "multiplicar"
numero1 = 10
numero2 = 5

# Estructura if-elif como switch-case
if operacion == "sumar":
    resultado = numero1 + numero2
    print(f"{numero1} + {numero2} = {resultado}")
elif operacion == "restar":
    resultado = numero1 - numero2
    print(f"{numero1} - {numero2} = {resultado}")
elif operacion == "multiplicar":
    resultado = numero1 * numero2
    print(f"{numero1} × {numero2} = {resultado}")
elif operacion == "dividir":
    if numero2 != 0:
        resultado = numero1 / numero2
        print(f"{numero1} ÷ {numero2} = {resultado}")
    else:
        print("Error: División por cero")
else:
    print(f"Operación '{operacion}' no reconocida")

# ============================================
# 4. DICCIONARIO CON FUNCIONES
# ============================================

print("\n=== DICCIONARIO CON FUNCIONES ===")

# Definir funciones para cada operación
def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b if b != 0 else "Error: División por cero"

# Diccionario que mapea operaciones a funciones
operaciones = {
    "sumar": sumar,
    "restar": restar,
    "multiplicar": multiplicar,
    "dividir": dividir
}

comando = "sumar"
num_a = 15
num_b = 3

# Ejecutar la función correspondiente
if comando in operaciones:
    resultado = operaciones[comando](num_a, num_b)
    print(f"Operación '{comando}': {num_a} y {num_b} = {resultado}")
else:
    print(f"Comando '{comando}' no reconocido")

# ============================================
# 5. EJEMPLO: MENÚ DE OPCIONES
# ============================================

print("\n=== EJEMPLO: MENÚ DE OPCIONES ===")

opcion = 2

print("=== MENÚ PRINCIPAL ===")
print("1. Ver perfil")
print("2. Configuración")
print("3. Ayuda")
print("4. Salir")
print("=" * 20)

# Simulación de selección (opción ya definida arriba)
print(f"Opción seleccionada: {opcion}")

# Procesar la opción con diccionario
menu = {
    1: "Mostrando perfil del usuario...",
    2: "Abriendo configuración...",
    3: "Mostrando ayuda...",
    4: "Saliendo del programa..."
}

mensaje = menu.get(opcion, "Opción no válida. Por favor, elige entre 1-4")
print(mensaje)

# ============================================
# 6. MATCH-CASE CON MÚLTIPLES VALORES
# ============================================

if sys.version_info >= (3, 10):
    print("\n=== MATCH-CASE CON MÚLTIPLES VALORES ===")
    
    mes_numero = 7
    
    # Múltiples valores en un solo case (usando |)
    match mes_numero:
        case 12 | 1 | 2:
            estacion = "Verano"  # Hemisferio Sur
        case 3 | 4 | 5:
            estacion = "Otoño"
        case 6 | 7 | 8:
            estacion = "Invierno"
        case 9 | 10 | 11:
            estacion = "Primavera"
        case _:
            estacion = "Mes inválido"
    
    print(f"Mes {mes_numero} corresponde a: {estacion}")

# ============================================
# 7. ALTERNATIVA CON RANGOS
# ============================================

print("\n=== ALTERNATIVA CON RANGOS ===")

calificacion = 85

# Usar if-elif para rangos
if 90 <= calificacion <= 100:
    letra = "A"
    comentario = "Excelente"
elif 80 <= calificacion < 90:
    letra = "B"
    comentario = "Muy bien"
elif 70 <= calificacion < 80:
    letra = "C"
    comentario = "Bien"
elif 60 <= calificacion < 70:
    letra = "D"
    comentario = "Suficiente"
elif 0 <= calificacion < 60:
    letra = "F"
    comentario = "Insuficiente"
else:
    letra = "?"
    comentario = "Calificación inválida"

print(f"Calificación: {calificacion} = {letra} ({comentario})")

# ============================================
# 8. EJEMPLO PRÁCTICO: CONVERSOR DE UNIDADES
# ============================================

print("\n=== EJEMPLO PRÁCTICO: CONVERSOR DE UNIDADES ===")

def convertir_temperatura(valor, unidad_origen):
    """Convierte temperaturas entre Celsius, Fahrenheit y Kelvin"""
    conversiones = {
        "C": {
            "descripcion": "Celsius",
            "a_fahrenheit": lambda c: (c * 9/5) + 32,
            "a_kelvin": lambda c: c + 273.15
        },
        "F": {
            "descripcion": "Fahrenheit",
            "a_celsius": lambda f: (f - 32) * 5/9,
            "a_kelvin": lambda f: (f - 32) * 5/9 + 273.15
        },
        "K": {
            "descripcion": "Kelvin",
            "a_celsius": lambda k: k - 273.15,
            "a_fahrenheit": lambda k: (k - 273.15) * 9/5 + 32
        }
    }
    
    if unidad_origen not in conversiones:
        return f"Unidad '{unidad_origen}' no reconocida"
    
    info = conversiones[unidad_origen]
    resultado = f"\n{valor}° {info['descripcion']} equivale a:\n"
    
    # Convertir a otras unidades
    if unidad_origen == "C":
        resultado += f"  • {info['a_fahrenheit'](valor):.2f}° Fahrenheit\n"
        resultado += f"  • {info['a_kelvin'](valor):.2f}° Kelvin"
    elif unidad_origen == "F":
        resultado += f"  • {info['a_celsius'](valor):.2f}° Celsius\n"
        resultado += f"  • {info['a_kelvin'](valor):.2f}° Kelvin"
    else:  # Kelvin
        resultado += f"  • {info['a_celsius'](valor):.2f}° Celsius\n"
        resultado += f"  • {info['a_fahrenheit'](valor):.2f}° Fahrenheit"
    
    return resultado

# Probar el conversor
temperatura = 25
unidad = "C"
print(convertir_temperatura(temperatura, unidad))

# ============================================
# BUENAS PRÁCTICAS
# ============================================

print("\n=== BUENAS PRÁCTICAS ===")
print("1. Usa match-case en Python 3.10+ para código más limpio")
print("2. Para versiones anteriores, usa diccionarios cuando sea posible")
print("3. Los diccionarios con funciones son muy potentes y flexibles")
print("4. Siempre incluye un caso por defecto (_, 'default', o get())")
print("5. Para rangos de valores, if-elif suele ser más apropiado")
print("6. Mantén cada caso simple y con una sola responsabilidad")

