#! /usr/bin/python3
# -*- coding: utf-8 -*-

# Ejemplo de programación concurrente 5 - Prog. s/ Redes - ET 29 DE 5
# 6to 7ma

# https://www.geeksforgeeks.org/python/multithreading-python-set-1/

"""
Copyright 2025 Alan Edmundo Etkin

Licencia MIT

Por la presente se concede permiso, sin cargo, a cualquier persona que obtenga una copia de este software y los archivos de documentación asociados (el "Software"), para tratar el Software sin restricción, incluyendo sin limitación los derechos a usar, copiar, modificar, fusionar, publicar, distribuir, sublicenciar y/o vender copias del Software, y para permitir que las personas a quienes se les proporciona el Software lo hagan, sujeto a las siguientes condiciones:

El aviso de derechos de autor anterior y este aviso de permiso se incluirán en todas las copias o partes sustanciales del Software.

EL SOFTWARE SE PROPORCIONA "TAL CUAL", SIN GARANTÍA DE NINGÚN TIPO, EXPRESA O IMPLÍCITA, INCLUYENDO, ENTRE OTRAS, LAS GARANTÍAS DE COMERCIABILIDAD, IDONEIDAD PARA UN PROPÓSITO PARTICULAR Y NO INFRACCIÓN. EN NINGÚN CASO LOS AUTORES O TITULARES DE LOS DERECHOS DE AUTOR SERÁN RESPONSABLES DE NINGUNA RECLAMACIÓN, DAÑOS U OTRAS RESPONSABILIDADES, YA SEA EN ACCIÓN CONTRACTUAL, EXTRACONTRACTUAL O DE OTRO TIPO, QUE SURJA DE, SE DERIVE DE O EN RELACIÓN CON EL SOFTWARE O EL USO U OTRAS RELACIONES CON EL MISMO.
"""

# Librería para frenar ejecución
# la función sleep opera en el nivel
# de los hilos
import time

# Almaceno la hora para cronometrar
# el programa
inicio = time.time()

# Librería para generar
# valores aleatorios
import random

# Este es el módulo para concurrencia
# con hilos de alto nivel de la librería
# estándar de Python
import concurrent.futures

# Generamos un diccionario con vectores
# para simular un origen y destino de datos
DATOS_ORIGEN = {
    "a": [1, 3, 5, 7, 9],
    "b": [2, 4, 6, 8],    
    "c": [0.5, 1.5, 2.5, 3.5],
    "d": [4.5, 6.5, 7.5, 8.5]
}

DATOS_DESTINO = {
    "a": [],
    "b": [],    
    "c": [],
    "d": []
}

# un vector para almacenar objetos Future
futures = []

# Una función que transfiere datos
# del origen al destino. Recibe la
# clave de la ubicación. Devuelve
# el valor True
def transferir(ubicacion):
    # selecciono los vectores
    # por ubicación
    v1 = DATOS_ORIGEN[ubicacion]
    v2 = DATOS_DESTINO[ubicacion]

    # Este bucle recorre los elementos
    # del vector de origen y los cambia
    # al vector de destino
    while True:
        # Espera aleatoria
        time.sleep(random.randint(0, 1)+random.random())
        # Compruebo que el vector no esté vacío
        if len(v1) > 0:
            dato = v1.pop(0) # pop extrae elementos
            print("Transfiriendo %s de %s" % (dato, ubicacion))
            # Append agrega elementos
            v2.append(dato)
        else:
            # Si el vector está vacío salgo del bucle
            break
    return True

# Esta clase crea un grupo de hilos obreros
# de forma similar a Pool en multiprocessing
# max_workers es un entero que indica cuántos
# hilos simultáneos se pueden ejecutar
grupo = concurrent.futures.ThreadPoolExecutor(max_workers=3)

# A cada hilo obrero le paso un llamado
# a la función con un conjunto de datos
for ubicacion in DATOS_ORIGEN:
    future = grupo.submit(transferir, ubicacion)
    # Agrego el objeto del hilo obrero
    # al vector
    futures.append(future)

# Acá podemos probar los métodos de Future
for x in range(len(futures)):
    print("Objeto Future (%s)" % x)
    print("Cancelled %s" % futures[x].cancelled())
    print("Running %s" % futures[x].running())
    print("Done %s" % futures[x].done())

# Relegamos la liberación de recursos para
# para que se pueda seguir ejecutando el hilo
# principal
grupo.shutdown(wait=False)

# Intentemos cancelar una tarea, por ejemplo, la "d"
time.sleep(2)
print("Intentando cancelar la tarea d")
if not futures[3].running():
    futures[3].cancel()
    print("La tarea d se canceló")

# Espero cuatro segundos a que termine la tarea "a"
# y muestro el resultado en caso que haya terminado.
# Si se excede el tiempo de espera, se generará una
# excepción que va a ser manejada por el bloque try
# except
try:
    resultado = futures[0].result(timeout=4)
    print("Resultado de a:", resultado)
except TimeoutError as e:
    print("Venció el tiempo de espera de la tarea a")

# Damos unos segundos para que se puedan transferir todos
# los datos
time.sleep(5)
print("Datos transferidos")
print(DATOS_DESTINO)
print("Datos no transferidos")
print(DATOS_ORIGEN)

# Calculo el total de segundos transcurridos y lo muestro
fin = time.time()
# %.3f me permite interpolar el tiempo usando solo 3 dígitos
# del valor de punto flotante que devuelve la función time
print("El tiempo transcurrido del programa es %.3f segundos" % (fin-inicio))