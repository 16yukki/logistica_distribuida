#! /usr/bin/python3
# -*- coding: utf-8 -*-

# Ejemplo de programación concurrente 2 - Prog. s/ Redes - ET 29 DE 5
# 6to 7ma

# https://www.geeksforgeeks.org/python/multiprocessing-python-set-1/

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
# La librería time permite frenar
# la ejecución con el método sleep
import time
# Importo la librería para valores
# pseudoaleatorios
import random

# Declaro una función que muestra el cuadrado del número
def cuadrado(x):
    print("Cuadrado")
    # Detengo la ejecución en este proceso por unos segundos
    # Especifico un valor
    # cualquiera entre 1 y 10
    espera = random.randint(1,10)
    print("Esperando %s segundos" % espera)
    time.sleep(espera)
    print("El cuadrado de %s es %s" % (x, x*x))

# Declaro una función que muestra el cubo del número
def cubo(x):
    print("Cubo")
    espera = random.randint(1,10)
    print("Esperando %s segundos" % espera)
    time.sleep(espera)
    print("El cubo de %s es %s" % (x, x*x*x))

if __name__ == "__main__":
    print("Segundo ejemplo de programación concurrente")
    print("Paquete multiprocessing")

    # Creamos procesos "a mano", sin la ayuda de un grupo
    # de procesos obreros, como en la clase Pool
    p1 = multiprocessing.Process(target=cuadrado, args=(3,))
    p2 = multiprocessing.Process(target=cubo, args=(5,))

    # Inicio la ejecución de los procesos
    p1.start()
    p2.start()
    print("Espero por el primero, el segundo lo mato si se pasa de 6 segundos")
    p2.join(7)
    if p2.is_alive():
        print("Matando el proceso %s" % p2.pid)
        p2.kill()
    p1.join()
    # En realidad, como termina el script este comando no es necesario
    # Lo que hace es liberar el espacio que utilizaba el proceso
    p1.close()

