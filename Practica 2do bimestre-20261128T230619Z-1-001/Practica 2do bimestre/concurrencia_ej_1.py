#! /usr/bin/python3
# -*- coding: utf-8 -*-

# Ejemplo de programación concurrente 1 - Prog. s/ Redes - ET 29 DE 5
# 6to 7ma

# https://www.geeksforgeeks.org/python/python-program-with-concurrency/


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

# Declaro una función que devuelve el cuadrado del número
def cuadrado(x):
    print("############ Función a cuadrado #############")
    print("Procesando el valor de entrada %s" % x)
    # Recupero el proceso en ejecución
    p = multiprocessing.current_process()
    # ¿Qué proceso se está ejecutando?
    print("El proceso en ejecución es %s id %s" % (p.name, p.pid))
    # ¿Qué proceso originó este subproceso?
    po = multiprocessing.parent_process()
    print("El proceso de origen es %s id %s" % (po.name, po.pid))

    # Si el valor de entrada es par detenemos la ejecución como
    # si se tratara de un proceso "costoso"
    if x % 2 == 0:
        print("Frenando la ejecución")
        time.sleep(2)

    print("Devolviendo %s con pid %s" % (x*x, p.pid))
    return x * x

if __name__ == "__main__":
    print("Primer ejemplo de programación concurrente")
    print("Paquete multiprocessing")

    # ¿Cuántos procesos paralelos soporta este equipo?
    print("Este equipo tiene %s núcleos" % multiprocessing.cpu_count())

    # Recupero el proceso maestro del script
    pm = multiprocessing.current_process()
    print("El proceso maestro del script es %s id %s" % (pm.name, pm.pid))

    # Definir un vector con números naturales
    # numeros = [1, 2, 3, 4, 5, 6]
    # Creo un vector list con los primeros 24 números naturales
    numeros = range(1, 25)

    # Crear un grupo (pool) para ejecución paralela
    # El bloque "with ... as grupo" evita que
    # el grupo siga recibiendo trabajos al salir
    # ya que se cierra el objeto
    with multiprocessing.Pool() as grupo:
        # Usamos el método map para llamar a la función 
        # en paralelo para cada elemento del vector
        # y devolver un vector resultante
        resultado = grupo.map(cuadrado, numeros)

    # Veamos cuántos procesos siguen activos al salir
    # de map
    print("Subprocesos que siguen activos")
    print(multiprocessing.active_children())

    """si se crea el objeto pool sin el bloque
    with, se puede controlar la ejecución con los
    métodos close y join"""

    # Mostrar los resultados
    print("Cuadrados de naturales")
    print(resultado)

