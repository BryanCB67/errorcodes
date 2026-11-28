#Primera excepción personalizada; hereda de Exception para comportarse como un error estándar de Python
class AgeTooSmallError(Exception):
    """Se lanza cuando la edad ingresada es menor al mínimo permitido (18 por defecto)."""

    #Constructor: recibe la edad ingresada y el límite mínimo se puede cambiar al llamarla si hace falta
    def __init__(self, age, threshold=18):
        #Guardamos la edad que causó el fallo por si se necesita inspeccionar después
        self.age = age
        #Guardamos el límite mínimo contra el que se comparó
        self.threshold = threshold
        #Construimos el mensaje legible del error
        message = f"Age {age} is below the allowed threshold of {threshold}"
        #Registramos el mensaje en la clase padre Exception para que funcione al imprimir err
        super().__init__(message)


#Segunda excepción personalizada cubre el caso opuesto (edades demasiado altas)
class AgeTooLargeError(Exception):
    """Se lanza cuando la edad ingresada supera el máximo permitido (120 por defecto)."""

    #Constructor igual que AgeTooSmallError pero con límite máximo de 120 por defecto
    def __init__(self, age, threshold=120):
        #Guardamos la edad que provocó el error
        self.age = age
        #Guardamos el límite máximo permitido
        self.threshold = threshold
        #Construimos el mensaje indicando qué valor superó el límite
        message = f"Age {age} is above the allowed threshold of {threshold}"
        #Enviamos el mensaje a Exception para que `str(err)` lo devuelva correctamente
        super().__init__(message)


def check_age(age):
    
    #Verifica que la edad esté dentro del rango válido 18 a 120.

   #Parámetros:
       # age int: Edad a validar.

   #Excepciones:
      #AgeTooSmallError: Si age < 18.
        #AgeTooLargeError: Si age > 120.
    
    #Si es menor de 18, cortamos la ejecución aquí y lanzamos AgeTooSmallError
    if age < 18:
        raise AgeTooSmallError(age)
    #Si no fue menor de 18, revisamos si pasa de 120; de ser así, lanzamos AgeTooLargeError
    elif age > 120:
        raise AgeTooLargeError(age)
    #Solo llega a esta línea si age está entre 18 y 120 inclusive
    print("Access granted")


#Bloque principal: controla entradas inválidas y captura nuestras excepciones personalizadas
try:
    #Pedimos la edad y la convertimos a entero.
    #¿Qué pasa si escriben letras abc, símbolos o decimales 20.5?
    #int() falla y lanza automáticamente ValueError, saltando directo al `except ValueError`.
    age = int(input("Enter your age: "))

    # Validamos la edad ingresada.
    # Si ocurre AgeTooSmallError o AgeTooLargeError, se detiene el `try` y salta al `except` respectivo.
    check_age(age)

#Entra aquí únicamente si int() falló por una entrada que no es número entero
except ValueError:
    print("Invalid input: Please enter a valid integer.")

#Entra aquí si check_age() lanzó AgeTooSmallError (por ejemplo, si ingresaron 15 o -3)
except AgeTooSmallError as err:
    #imprime el mensaje armado dentro de AgeTooSmallError.__init__
    print(f"Custom exception caught: {err}")

#Entra aquí si check_age() lanzó AgeTooLargeError (por ejemplo, si ingresaron 121 o 200)
except AgeTooLargeError as err:
    # Imprime el mensaje armado dentro de AgeTooLargeError.__init__
    print(f"Custom exception caught: {err}")

#Se ejecuta SIEMPRE al final del bloque, sin importar qué pasó arriba:
#Edad válida 18-120: imprime Access granted y luego este mensaje.
#Cualquier error ValueError, AgeTooSmallError o AgeTooLargeError: imprime el error y luego este mensaje.
finally:
    print("Code processing finished!")