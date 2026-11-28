#Módulo de pruebas para el manejo de los 5 errores más comunes en Python.
#Guía rápida para técnicos:
#1.Llama a probar_errores caso pasando un número entero del 1 al 5.
#2.Cada número dispara una excepción distinta para verificar que el try except la atrape sin cerrar el programa.
#3.Si pasas un número fuera del 1 al 5, no ocurre ningún error y el bloque try termina normal.

#Definimos la función principal que recibe el número de caso a probar int del 1 al 5
def probar_errores(caso):
    #Creamos una lista de ejemplo con 3 elementos índices válidos: 0, 1 y 2
    numeros = [10, 20, 30]
    #Creamos un diccionario de ejemplo con dos claves existentes: nombre y edad
    usuario = {"nombre": "Ana", "edad": 25}

    #Iniciamos el bloque try para vigilar cualquier error que ocurra dentro de estas líneas
    try:
        #Caso 1: verificamos si se pidió probar ValueError
        if caso == 1:
            #Intentamos convertir el texto abc a entero como el tipo es str pero el valor no es numérico, Python lanza ValueError
            valor = int("abc")
            #Si en lugar de "abc" fuera 123, esta línea funcionaría sin entrar a ningún except
        #Caso 2: verificamos si se pidió probar TypeError
        elif caso == 2:
            #Intentamos concatenar un texto str con un número entero int como los tipos son incompatibles, lanza TypeError
            resultado = "Edad: " + 25
            #Para evitar este error habría que convertir el número con str25 o usar un f-string
        #Caso 3: verificamos si se pidió probar ZeroDivisionError
        elif caso == 3:
            #Dividimos 100 entre 0 como no es una operación válida, Python lanza ZeroDivisionError
            division = 100 / 0
            #Si el divisor fuera cualquier número distinto de 0, el cálculo seguiría normal
        #Caso 4: verificamos si se pidió probar IndexError
        elif caso == 4:
            #Intentamos leer la posición 5 de la lista, pero solo tiene 3 elementos índices 0, 1 y 2, así que lanza IndexError
            elemento = numeros[5]
            #Si usáramos numeros0, numeros1 o numeros2, devolvería el valor sin fallar
        #Caso 5: verificamos si se pidió probar KeyError
        elif caso == 5:
            #Buscamos la clave telefono en el diccionario, pero no existe, por lo que lanza KeyError
            dato = usuario["telefono"]
            #Si consultáramos usuario nombre o usuario edad, devolvería el dato sin error

    #Se ejecuta si int() recibió un tipo válido str pero con un contenido que no representa un entero
    except ValueError as err:
        #Imprimimos el detalle del ValueError sin que el programa se detenga
        print(f"ValueError capturado: {err}")
    #Se ejecuta si se intentó operar con tipos de datos incompatibles entre sí
    except TypeError as err:
        #Imprimimos el detalle del TypeError para saber qué tipos chocaron
        print(f"TypeError capturado: {err}")
    #Se ejecuta si alguna operación intentó dividir entre cero
    except ZeroDivisionError as err:
        #Imprimimos el aviso de división entre cero controlada
        print(f"ZeroDivisionError capturado: {err}")
    #Se ejecuta si se intentó acceder a una posición inexistente en una lista o tupla
    except IndexError as err:
        #Imprimimos el detalle del IndexError indicando que el índice está fuera de rango
        print(f"IndexError capturado: {err}")
    #Se ejecuta si se pidió una clave que no está registrada en el diccionario
    except KeyError as err:
        #Imprimimos el nombre de la clave faltante err guarda esa clave
        print(f"KeyError capturado: la clave {err} no existe")

#Recorremos los números del 1 al 5 range1, 6 llega hasta 5 para probar automáticamente los 5 errores
for i in range(1, 6):
    #Llamamos a la función con cada número de caso; si alguno falla, el except lo atrapa y el ciclo continúa con el siguiente
    probar_errores(i)