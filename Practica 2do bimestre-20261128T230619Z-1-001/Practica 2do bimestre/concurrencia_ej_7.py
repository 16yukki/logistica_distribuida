#! /usr/bin/python3
# -*- coding: utf-8 -*-

# Ejemplo de programación concurrente 7 - Prog. s/ Redes - ET 29 DE 5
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
# con la clase Semaphore. Por medio de los bloqueos
# se impide que se descarguen más del máximo establecido
# de archivos simultáneos.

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

from threading import Thread, Lock, get_ident, Semaphore

# Este ejemplo implementa un semáforo que permite
# sólo 2 operaciones (simuladas) de transferencia
# de datos simultáneas

archivos = ["Batman Regresa.mp4", "Scary Movie.mov",
"Homo Argentum.avi", "El Hombre Araña.mp4", "F1.avi",
"Estado Eléctrico.mov"]


def descargar(archivo, semaforo):
    # simula una descarga de archivo

    # Obtener la identificación del hilo
    ident = get_ident()
    
    # Intento liberar el semáforo
    print("%s: Solicitando desbloqueo del semáforo" % ident)
    semaforo.acquire()

    print("%s: Descargando %s" % (ident, archivo))
    espera = random.randint(0, 5)
    print("%s: Tiempo de descarga %s" % (ident, espera))
    time.sleep(espera)
    print("%s: Finalizó la descarga" % ident)
    semaforo.release()

if __name__ == "__main__":
    # Recorro los títulos a descargar, y creo un thread
    # para cada uno. Paso el semáforo a cada hilo

    # Creo un semáforo para limitar las descargas
    semaforo = Semaphore(value=2)

    for item in archivos:
        t = Thread(target=descargar, args=(item, semaforo))
        t.start()

