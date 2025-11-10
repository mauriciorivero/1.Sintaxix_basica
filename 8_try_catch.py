"""
MANEJO DE EXCEPCIONES (TRY-CATCH) EN PYTHON
============================================

En Python, el manejo de excepciones se hace con try-except (no try-catch).
Permite capturar y manejar errores de manera controlada, evitando que el programa se detenga.

Sintaxis básica:
    try:
        # código que puede generar un error
    except TipoDeError:
        # código para manejar el error
    else:
        # código que se ejecuta si NO hay error
    finally:
        # código que SIEMPRE se ejecuta
"""

# ============================================
# 1. TRY-EXCEPT BÁSICO
# ============================================

print("=== TRY-EXCEPT BÁSICO ===")

# Sin manejo de excepciones (esto causaría un error)
print("Intentando dividir entre cero:")

try:
    resultado = 10 / 0  # Esto genera ZeroDivisionError
    print(f"Resultado: {resultado}")
except:
    # Captura cualquier excepción
    print("✗ Error: No se puede dividir entre cero")

print("El programa continúa ejecutándose...\n")

# ============================================
# 2. CAPTURAR EXCEPCIONES ESPECÍFICAS
# ============================================

print("=== CAPTURAR EXCEPCIONES ESPECÍFICAS ===")

# Capturar ZeroDivisionError específicamente
try:
    numero = 10 / 0
except ZeroDivisionError:
    print("✗ Error: División entre cero no permitida")

# Capturar ValueError
try:
    numero = int("abc")  # No se puede convertir texto a número
except ValueError:
    print("✗ Error: No se puede convertir el texto a número")

# Capturar TypeError
try:
    resultado = "texto" + 5  # No se pueden sumar string y número
except TypeError:
    print("✗ Error: Tipos de datos incompatibles")

# ============================================
# 3. MÚLTIPLES EXCEPCIONES
# ============================================

print("\n=== MÚLTIPLES EXCEPCIONES ===")

def dividir(a, b):
    """Función que divide dos números"""
    try:
        resultado = a / b
        return resultado
    except ZeroDivisionError:
        return "Error: No se puede dividir entre cero"
    except TypeError:
        return "Error: Los valores deben ser números"

# Probar diferentes casos
print(f"10 / 2 = {dividir(10, 2)}")
print(f"10 / 0 = {dividir(10, 0)}")
print(f"10 / 'a' = {dividir(10, 'a')}")

# ============================================
# 4. CAPTURAR MÚLTIPLES EXCEPCIONES EN UN BLOQUE
# ============================================

print("\n=== CAPTURAR MÚLTIPLES EXCEPCIONES ===")

# Capturar varios tipos de error con el mismo manejador
try:
    # Descomentar una de estas líneas para probar:
    # resultado = 10 / 0  # ZeroDivisionError
    resultado = int("texto")  # ValueError
    # resultado = [1, 2, 3][10]  # IndexError
except (ZeroDivisionError, ValueError, IndexError) as error:
    print(f"✗ Error capturado: {type(error).__name__}")
    print(f"  Mensaje: {error}")

# ============================================
# 5. OBTENER INFORMACIÓN DEL ERROR
# ============================================

print("\n=== OBTENER INFORMACIÓN DEL ERROR ===")

try:
    lista = [1, 2, 3]
    elemento = lista[10]  # Índice fuera de rango
except IndexError as error:
    print(f"Tipo de error: {type(error).__name__}")
    print(f"Mensaje de error: {error}")
    print(f"Error completo: {repr(error)}")

# ============================================
# 6. BLOQUE ELSE (SE EJECUTA SI NO HAY ERROR)
# ============================================

print("\n=== BLOQUE ELSE ===")

def leer_archivo_simulado(nombre_archivo):
    """Simula la lectura de un archivo"""
    try:
        if nombre_archivo == "datos.txt":
            contenido = "Contenido del archivo"
            print(f"✓ Archivo '{nombre_archivo}' abierto correctamente")
            return contenido
        else:
            raise FileNotFoundError("Archivo no encontrado")
    except FileNotFoundError as error:
        print(f"✗ Error: {error}")
        return None
    else:
        # Se ejecuta solo si NO hubo excepciones
        print("→ Lectura completada exitosamente")

# Probar con archivo existente
print("Caso 1: Archivo existente")
contenido = leer_archivo_simulado("datos.txt")

print("\nCaso 2: Archivo inexistente")
contenido = leer_archivo_simulado("inexistente.txt")

# ============================================
# 7. BLOQUE FINALLY (SIEMPRE SE EJECUTA)
# ============================================

print("\n=== BLOQUE FINALLY ===")

def procesar_datos(usar_error=False):
    """Demuestra el uso de finally"""
    try:
        print("  Iniciando proceso...")
        if usar_error:
            raise ValueError("Error simulado")
        print("  Proceso completado")
        return "Éxito"
    except ValueError as error:
        print(f"  Error durante el proceso: {error}")
        return "Fallo"
    finally:
        # Este bloque SIEMPRE se ejecuta, haya o no error
        print("  Limpiando recursos...")

# Caso sin error
print("Caso 1: Sin error")
resultado = procesar_datos(usar_error=False)
print(f"Resultado: {resultado}\n")

# Caso con error
print("Caso 2: Con error")
resultado = procesar_datos(usar_error=True)
print(f"Resultado: {resultado}\n")

# ============================================
# 8. LANZAR EXCEPCIONES CON RAISE
# ============================================

print("=== LANZAR EXCEPCIONES CON RAISE ===")

def validar_edad(edad):
    """Valida que la edad sea un valor razonable"""
    try:
        if not isinstance(edad, int):
            raise TypeError("La edad debe ser un número entero")
        if edad < 0:
            raise ValueError("La edad no puede ser negativa")
        if edad > 120:
            raise ValueError("La edad no puede ser mayor a 120")
        
        print(f"✓ Edad válida: {edad} años")
        return True
    except (TypeError, ValueError) as error:
        print(f"✗ Error de validación: {error}")
        return False

# Probar diferentes casos
validar_edad(25)        # Válido
validar_edad(-5)        # Negativo
validar_edad(150)       # Muy alto
validar_edad("veinte")  # Tipo incorrecto

# ============================================
# 9. EXCEPCIONES PERSONALIZADAS
# ============================================

print("\n=== EXCEPCIONES PERSONALIZADAS ===")

# Crear una excepción personalizada
class SaldoInsuficienteError(Exception):
    """Excepción personalizada para saldo insuficiente"""
    def __init__(self, saldo, monto):
        self.saldo = saldo
        self.monto = monto
        mensaje = f"Saldo insuficiente. Tienes ${saldo} pero intentas retirar ${monto}"
        super().__init__(mensaje)

class CuentaBancaria:
    """Clase que simula una cuenta bancaria"""
    def __init__(self, saldo_inicial):
        self.saldo = saldo_inicial
    
    def retirar(self, monto):
        """Retira dinero de la cuenta"""
        try:
            if monto > self.saldo:
                raise SaldoInsuficienteError(self.saldo, monto)
            self.saldo -= monto
            print(f"✓ Retiro exitoso: ${monto}")
            print(f"  Saldo restante: ${self.saldo}")
        except SaldoInsuficienteError as error:
            print(f"✗ {error}")

# Usar la clase
cuenta = CuentaBancaria(1000)
cuenta.retirar(500)   # Exitoso
cuenta.retirar(800)   # Fallará por saldo insuficiente

# ============================================
# 10. ERRORES COMUNES Y CÓMO MANEJARLOS
# ============================================

print("\n=== ERRORES COMUNES ===")

# FileNotFoundError
print("1. FileNotFoundError:")
try:
    # Intentar abrir un archivo que no existe
    archivo = open("archivo_inexistente.txt", "r")
except FileNotFoundError:
    print("   ✗ El archivo no existe")

# KeyError
print("\n2. KeyError:")
diccionario = {"nombre": "Juan", "edad": 30}
try:
    valor = diccionario["telefono"]  # Clave no existe
except KeyError:
    print("   ✗ La clave no existe en el diccionario")
    print(f"   Claves disponibles: {list(diccionario.keys())}")

# AttributeError
print("\n3. AttributeError:")
try:
    texto = "Hola"
    texto.append("!")  # Los strings no tienen método append
except AttributeError:
    print("   ✗ El objeto no tiene ese atributo/método")

# ImportError
print("\n4. ImportError:")
try:
    import modulo_inexistente
except ImportError:
    print("   ✗ El módulo no se puede importar")

# ============================================
# 11. EJEMPLO PRÁCTICO: CALCULADORA ROBUSTA
# ============================================

print("\n=== EJEMPLO PRÁCTICO: CALCULADORA ===")

def calculadora(operacion, num1, num2):
    """Calculadora con manejo de excepciones"""
    try:
        # Validar que los números sean numéricos
        num1 = float(num1)
        num2 = float(num2)
        
        # Realizar la operación
        if operacion == "+":
            resultado = num1 + num2
        elif operacion == "-":
            resultado = num1 - num2
        elif operacion == "*":
            resultado = num1 * num2
        elif operacion == "/":
            if num2 == 0:
                raise ZeroDivisionError("No se puede dividir entre cero")
            resultado = num1 / num2
        else:
            raise ValueError(f"Operación '{operacion}' no reconocida")
        
        print(f"✓ {num1} {operacion} {num2} = {resultado}")
        return resultado
        
    except ValueError as error:
        print(f"✗ Error de valor: {error}")
        return None
    except ZeroDivisionError as error:
        print(f"✗ Error matemático: {error}")
        return None
    except Exception as error:
        print(f"✗ Error inesperado: {error}")
        return None
    finally:
        print("  Operación finalizada\n")

# Probar diferentes casos
calculadora("+", 10, 5)      # Suma normal
calculadora("/", 10, 2)      # División normal
calculadora("/", 10, 0)      # División por cero
calculadora("^", 10, 5)      # Operación inválida
calculadora("+", "abc", 5)   # Valor no numérico

# ============================================
# 12. EJEMPLO PRÁCTICO: VALIDACIÓN DE DATOS
# ============================================

print("=== EJEMPLO PRÁCTICO: VALIDACIÓN DE DATOS ===")

def registrar_usuario(datos_usuario):
    """Registra un usuario validando sus datos"""
    errores = []
    
    try:
        # Validar nombre
        nombre = datos_usuario.get("nombre", "").strip()
        if not nombre:
            errores.append("El nombre es obligatorio")
        elif len(nombre) < 2:
            errores.append("El nombre debe tener al menos 2 caracteres")
        
        # Validar edad
        try:
            edad = int(datos_usuario.get("edad", 0))
            if edad < 18:
                errores.append("Debes ser mayor de 18 años")
            elif edad > 120:
                errores.append("Edad no válida")
        except (ValueError, TypeError):
            errores.append("La edad debe ser un número válido")
        
        # Validar email
        email = datos_usuario.get("email", "")
        if "@" not in email or "." not in email:
            errores.append("Email no válido")
        
        # Si hay errores, lanzar excepción
        if errores:
            raise ValueError("Datos de usuario inválidos")
        
        print(f"✓ Usuario registrado exitosamente:")
        print(f"  Nombre: {nombre}")
        print(f"  Edad: {edad}")
        print(f"  Email: {email}")
        return True
        
    except ValueError:
        print("✗ Error en el registro:")
        for error in errores:
            print(f"  • {error}")
        return False
    except Exception as error:
        print(f"✗ Error inesperado: {error}")
        return False

# Caso 1: Datos válidos
print("Caso 1: Datos válidos")
usuario_valido = {
    "nombre": "Ana García",
    "edad": 25,
    "email": "ana@example.com"
}
registrar_usuario(usuario_valido)

# Caso 2: Datos inválidos
print("\nCaso 2: Datos inválidos")
usuario_invalido = {
    "nombre": "B",
    "edad": 15,
    "email": "correo-invalido"
}
registrar_usuario(usuario_invalido)

# ============================================
# 13. RE-LANZAR EXCEPCIONES
# ============================================

print("\n=== RE-LANZAR EXCEPCIONES ===")

def nivel1():
    """Función que genera un error"""
    raise ValueError("Error en nivel 1")

def nivel2():
    """Función que captura y re-lanza el error"""
    try:
        print("  Ejecutando nivel 2...")
        nivel1()
    except ValueError as error:
        print(f"  Capturado en nivel 2: {error}")
        print("  Re-lanzando la excepción...")
        raise  # Re-lanza la misma excepción

def nivel3():
    """Función que maneja el error final"""
    try:
        print("Ejecutando nivel 3...")
        nivel2()
    except ValueError as error:
        print(f"✗ Error manejado en nivel 3: {error}")

nivel3()

# ============================================
# 14. CONTEXT MANAGERS (WITH)
# ============================================

print("\n=== CONTEXT MANAGERS (WITH) ===")

# Simulación de context manager
class Conexion:
    """Simula una conexión a base de datos"""
    def __init__(self, nombre):
        self.nombre = nombre
        self.conectado = False
    
    def __enter__(self):
        """Se ejecuta al entrar al bloque with"""
        print(f"  Abriendo conexión a {self.nombre}...")
        self.conectado = True
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Se ejecuta al salir del bloque with (incluso si hay error)"""
        print(f"  Cerrando conexión a {self.nombre}...")
        self.conectado = False
        if exc_type:
            print(f"  Error detectado: {exc_type.__name__}")
        return False  # No suprime la excepción

# Uso sin errores
print("Caso 1: Sin errores")
try:
    with Conexion("BaseDatos1") as conn:
        print(f"  Conexión activa: {conn.conectado}")
        print("  Realizando operaciones...")
except Exception as error:
    print(f"Error: {error}")

# Uso con error
print("\nCaso 2: Con error")
try:
    with Conexion("BaseDatos2") as conn:
        print(f"  Conexión activa: {conn.conectado}")
        raise RuntimeError("Error durante la operación")
except RuntimeError as error:
    print(f"  Error capturado: {error}")

# ============================================
# BUENAS PRÁCTICAS
# ============================================

print("\n=== BUENAS PRÁCTICAS ===")
print("1. Captura excepciones específicas, no uses 'except' genérico")
print("2. No captures excepciones que no puedes manejar adecuadamente")
print("3. Usa finally para limpieza de recursos (cerrar archivos, conexiones)")
print("4. Proporciona mensajes de error claros y útiles")
print("5. Registra los errores en logs para debugging")
print("6. No uses excepciones para control de flujo normal")
print("7. Crea excepciones personalizadas para tu dominio de negocio")
print("8. Usa 'with' para manejar recursos automáticamente")
print("9. Re-lanza excepciones cuando no puedas manejarlas completamente")
print("10. Valida datos ANTES de procesarlos cuando sea posible")

