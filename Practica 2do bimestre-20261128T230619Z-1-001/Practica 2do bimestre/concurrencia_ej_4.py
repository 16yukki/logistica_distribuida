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
# pseudoaleatórios
import random

# La formación de Ferro contra Colegiales
FORMACION = ("Monetti", "Vallejos", "Boolsen", "Lorenzo",
"Meritello", "Ayala", "Cosi", "Olguín", "Campos", "Montiel", "Benegas")

def emitir(conexion, formacion):
    for jugador in formacion:
        time.sleep(random.randint(0,2) + random.random())
        conexion.send(jugador)
    conexion.send("Listo")
    conexion.close()
    return

def recibir(conexion):
    print("Formación de Ferro:")
    while True:
        texto = conexion.recv()
        if texto == "Listo":
            conexion.close()
            break
        else:
            print(texto)
    return

if __name__ == "__main__":
    print("Cuarto ejemplo de programación concurrente")
    print("Paquete multiprocessing")

    # Pipe es una conexión de extremo a extremo
    conexion_primaria, conexion_secundaria = multiprocessing.Pipe()

    p1 = multiprocessing.Process(target=emitir, args=(conexion_primaria, FORMACION))
    p2 = multiprocessing.Process(target=recibir, args=(conexion_secundaria,))

    # Inicio la ejecución de los procesos
    p1.start()
    p2.start()
    p1.join()
    p1.close()
    p2.join()
    p2.close()

