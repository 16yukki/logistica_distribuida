#! /usr/bin/python3
# -*- coding: utf-8 -*-

# Ejemplo de programación concurrente 4 - Prog. s/ Redes - ET 29 DE 5
# 6to 7ma

# https://www.geeksforgeeks.org/python/multiprocessing-python-set-2/

"""
Copyright 2025 Alan Edmundo Etkin

Licencia MIT

Por la presente se concede permiso, sin cargo, a cualquier persona que obtenga una copia de este software y los archivos de documentación asociados (el "Software"), para tratar el Software sin restricción, incluyendo sin limitación los derechos a usar, copiar, modificar, fusionar, publicar, distribuir, sublicenciar y/o vender copias del Software, y para permitir que las personas a quienes se les proporciona el Software lo hagan, sujeto a las siguientes condiciones:

El aviso de derechos de autor anterior y este aviso de permiso se incluirán en todas las copias o partes sustanciales del Software.

EL SOFTWARE SE PROPORCIONA "TAL CUAL", SIN GARANTÍA DE NINGÚN TIPO, EXPRESA O IMPLÍCITA, INCLUYENDO, ENTRE OTRAS, LAS GARANTÍAS DE COMERCIABILIDAD, IDONEIDAD PARA UN PROPÓSITO PARTICULAR Y NO INFRACCIÓN. EN NINGÚN CASO LOS AUTORES O TITULARES DE LOS DERECHOS DE AUTOR SERÁN RESPONSABLES DE NINGUNA RECLAMACIÓN, DAÑOS U OTRAS RESPONSABILIDADES, YA SEA EN ACCIÓN CONTRACTUAL, EXTRACONTRACTUAL O DE OTRO TIPO, QUE SURJA DE, SE DERIVE DE O EN RELACIÓN CON EL SOFTWARE O EL USO U OTRAS RELACIONES CON EL MISMO.
"""



# Cargo el paquete de la librería estándar para
# manejo de procesos en paralelo
import multiprocessing
# la librería time permite frenar
# la ejecución con el método sleep
import time
# importo la librería para valores
# pseudoaleatorios
import random

NUMEROS = ("ancho", "dos", "tres", "cuatro", "cinco", "seis", "siete", "sota (10)", "sota (11)", "rey")
PALOS = ("espada", "oro", "copas", "basto")
baraja = list()

# armamos la baraja para truco
for numero in NUMEROS:
    for palo in PALOS:
        baraja.append((numero, palo))

# Mezclamos la baraja
random.shuffle(baraja)

# Declaro una función que muestra el cuadrado del número
def sacar_cartas(q):
    while not q.empty():
        # Mientras no se hayan terminado
        # simulo el "delay" de tomar una carta
        # y agarro una
        time.sleep(random.randint(1, 2))
        # Acá tenemos que volver a comprobar
        # que la cola no la haya vaciado otro proceso
        # si no se va a colgar el script. La causa es
        # que estamos llamando a .get despues de una
        # pausa (en cada pasada del bucle)
        if not q.empty():
            carta = q.get()
            proceso = multiprocessing.current_process()
            print("PID %s tomó el %s de %s" % (proceso.pid, carta[0], carta[1]))
        else:
            print("PID %s: No hay más cartas" % proceso.pid)
    return

if __name__ == "__main__":
    print("Tercer ejemplo de programación concurrente")
    print("Paquete multiprocessing")

    # Queue es una cola de elementos que es compartida
    # entre todos los procesos (padre e hijos)
    q = multiprocessing.Queue()
    for carta in baraja:
        q.put(carta)

    # Creamos procesos "a mano", sin la ayuda de un grupo
    # de procesos obreros, como en la clase Pool
    # Le pasamos la función para sacar cartas y
    # la cola (baraja) compartida de cartas
    p1 = multiprocessing.Process(target=sacar_cartas, args=(q,))
    p2 = multiprocessing.Process(target=sacar_cartas, args=(q,))

    # Inicio la ejecución de los procesos
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    p1.close()
    p2.close()
    # Finalizamos la cola
    q.close()


