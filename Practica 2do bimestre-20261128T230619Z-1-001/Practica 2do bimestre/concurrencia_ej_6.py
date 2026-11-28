#! /usr/bin/python3
# -*- coding: utf-8 -*-

# Ejemplo de programación concurrente 6 - Prog. s/ Redes - ET 29 DE 5
# 6to 7ma

# https://realpython.com/python-thread-lock/#race-conditions
# https://docs.python.org/es/3.13/library/threading.html

"""
Copyright 2025 Alan Edmundo Etkin

Licencia MIT

Por la presente se concede permiso, sin cargo, a cualquier persona que obtenga una copia de este software y los archivos de documentación asociados (el "Software"), para tratar el Software sin restricción, incluyendo sin limitación los derechos a usar, copiar, modificar, fusionar, publicar, distribuir, sublicenciar y/o vender copias del Software, y para permitir que las personas a quienes se les proporciona el Software lo hagan, sujeto a las siguientes condiciones:

El aviso de derechos de autor anterior y este aviso de permiso se incluirán en todas las copias o partes sustanciales del Software.

EL SOFTWARE SE PROPORCIONA "TAL CUAL", SIN GARANTÍA DE NINGÚN TIPO, EXPRESA O IMPLÍCITA, INCLUYENDO, ENTRE OTRAS, LAS GARANTÍAS DE COMERCIABILIDAD, IDONEIDAD PARA UN PROPÓSITO PARTICULAR Y NO INFRACCIÓN. EN NINGÚN CASO LOS AUTORES O TITULARES DE LOS DERECHOS DE AUTOR SERÁN RESPONSABLES DE NINGUNA RECLAMACIÓN, DAÑOS U OTRAS RESPONSABILIDADES, YA SEA EN ACCIÓN CONTRACTUAL, EXTRACONTRACTUAL O DE OTRO TIPO, QUE SURJA DE, SE DERIVE DE O EN RELACIÓN CON EL SOFTWARE O EL USO U OTRAS RELACIONES CON EL MISMO.
"""

# Script demostrativo de hilos y señalización
# con la clase Lock. Por medio de los bloqueos
# se impide que se inicie el procesamiento de
# un archivo hasta que no finalice su descarga.

# Librería para frenar ejecución
# la función sleep opera en el nivel
# de los hilos
import time

# Librería para generar
# valores aleatorios
import random

# Este es el módulo para concurrencia
# con hilos de alto nivel pero que permite
# control pormenorizado de hilos. Pertenece
# a la librería estándar de Python

from threading import Thread, Lock, get_ident

# Este ejempo que establece una exclusión mutua
# por cada instancia de transferencia de datos
# de manera que sólo se pueda iniciar un procesamiento
# sobre los datos transferidos una vez que finalizó
# la transmisión. Es un caso donde son relevantes
# las condiciones de sincronización o de carrera

archivos = ["Batman Regresa.mp4", "Scary Movie.mov",
"Homo Argentum.avi", "El Hombre Araña.mp4", "F1.avi",
"Estado Eléctrico.mov"]

# Vector para almacenar los objetos Lock
locks = []

def descargar(archivo, lock):
    # simula una descarga de archivo
    
    # adquiero el lock para reservar el espacio
    exito = lock.acquire()

    # Obtener la identificación del hilo
    ident = get_ident()

    print("%s: Descargando %s" % (ident, archivo))
    print("%s: Se cerró el lock: %s" % (ident, exito))
    espera = random.randint(0, 5)
    print("%s: Tiempo de descarga %s" % (ident, espera))
    time.sleep(espera)
    print("%s: Finalizó la descarga" % ident)
    lock.release()

def procesar(archivo, lock):
    # simula el procesamiento del archivo

    # Obtener la identificación del hilo
    ident = get_ident()

    # Comprobar si el lock está cerrado
    print("%s: el lock está disponible: %s" % (
        ident, lock.locked()))

    # Adquirir o esperar por el lock
    exito = lock.acquire()

    print("%s: Desbloqueo exitoso: %s" % (ident, exito))
    print("%s: Procesando %s" % (ident, archivo))

    espera = random.randint(0, 5)
    print("%s: Tiempo de procesamiento: %s" % (ident,
        espera))
    time.sleep(espera)
    print("%s: fin de proceso" % ident)
    lock.release()

if __name__ == "__main__":
    # Recorro los títulos a descargar, asigno un lock
    # y lo agrego al vector y creo el thread para cada
    # descarga
    for item in archivos:
        lock = Lock()
        locks.append(lock)
        t = Thread(target=descargar, args=(item, lock))
        t.start()

    # Recorro de nuevo los títulos pero ahora programo
    # el procesamiento de los archivos descargados
    for x in range(len(archivos)):
        lock = locks[x]
        t = Thread(target=procesar, args=(archivos[x], lock))
        t.start()

