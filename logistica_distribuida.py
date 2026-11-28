#! /usr/bin/python3
# -*- coding: utf-8 -*-

# Sistema de logística y distribución de mercadería

# Cargo los paquetes de la librería estándar para procesos, hilos y tiempos
import multiprocessing
import threading
import time
import random
import concurrent.futures

NUM_CAMIONES = 3


def mostrar(mensaje):
    # Identifico el proceso y el hilo que están ejecutando cada acción
    proceso = multiprocessing.current_process()
    hilo = threading.current_thread()
    print("[Proceso %s PID %s] [Hilo %s ID %s] %s" % (
        proceso.name,
        proceso.pid,
        hilo.name,
        threading.get_ident(),
        mensaje,
    ), flush=True)


def recepcion_pedidos(cola_pedidos):
    # Muestro los datos del proceso de recepción y de su proceso padre
    proceso_padre = multiprocessing.parent_process()
    mostrar("Proceso de recepción iniciado. Padre: %s PID %s" % (
        proceso_padre.name, proceso_padre.pid))

    # Cada pedido contiene un identificador, un destino, un producto y una cantidad
    pedidos = [
        {"id": "P001", "destino": "Escuela Técnica 1", "producto": "Cajas de alimentos", "cantidad": 35},
        {"id": "P002", "destino": "Almacén San Martín", "producto": "Cajas de alimentos", "cantidad": 25},
        {"id": "P003", "destino": "Comedor Los Pinos", "producto": "Cajas de alimentos", "cantidad": 40},
        {"id": "P004", "destino": "Hospital Central", "producto": "Cajas de alimentos", "cantidad": 30},
        {"id": "P005", "destino": "Mercado del Sur", "producto": "Cajas de alimentos", "cantidad": 45},
        {"id": "P006", "destino": "Centro Vecinal", "producto": "Cajas de alimentos", "cantidad": 20},
        {"id": "P007", "destino": "Comedor La Plaza", "producto": "Cajas de alimentos", "cantidad": 35},
        {"id": "P008", "destino": "Almacén Belgrano", "producto": "Cajas de alimentos", "cantidad": 30},
    ]

    # Simulo la llegada escalonada de los pedidos y los ingreso a la cola compartida
    for pedido in pedidos:
        time.sleep(random.uniform(0.3, 0.8))
        cola_pedidos.put(pedido)
        mostrar("Pedido %s recibido para %s: %s unidades de %s" % (
            pedido["id"], pedido["destino"], pedido["cantidad"], pedido["producto"]))

    # Envío una señal FIN para cada camión, para que todos puedan terminar
    for camion in range(NUM_CAMIONES):
        cola_pedidos.put("FIN")
    mostrar("Finalizó la recepción. Se enviaron %s señales FIN" % NUM_CAMIONES)


def procesar_envio(numero_camion, cola_pedidos, lock_cola,
                   lock_inventario, semaforo_bahias, inventario):
    # Cada hilo representa un camión que retira pedidos hasta recibir FIN
    mostrar("Camión %s listo para trabajar" % numero_camion)

    while True:
        # Este Lock organiza el acceso de los hilos a la cola.
        # multiprocessing.Queue sincroniza por sí misma la comunicación entre procesos.
        with lock_cola:
            pedido = cola_pedidos.get()

        if pedido == "FIN":
            mostrar("Camión %s recibió FIN y termina su turno" % numero_camion)
            break

        mostrar("Camión %s retiró el pedido %s" % (numero_camion, pedido["id"]))

        # El semáforo deja pasar como máximo dos camiones a las bahías de carga
        semaforo_bahias.acquire()
        try:
            mostrar("Camión %s ingresó a una bahía de carga" % numero_camion)
            time.sleep(random.uniform(0.4, 0.9))
            mostrar("Camión %s terminó la preparación de carga" % numero_camion)
        finally:
            # Libero la bahía para que otro camión pueda utilizarla
            semaforo_bahias.release()
            mostrar("Camión %s salió y liberó la bahía" % numero_camion)

        # El Lock protege la comprobación y el descuento del inventario compartido
        with lock_inventario:
            cantidad = pedido["cantidad"]
            if inventario["stock_disponible"] >= cantidad:
                inventario["stock_disponible"] -= cantidad
                despacho_confirmado = True
                stock_restante = inventario["stock_disponible"]
                mostrar("Pedido %s confirmado. Se descuentan %s unidades; stock restante: %s" % (
                    pedido["id"], cantidad, stock_restante))
            else:
                despacho_confirmado = False
                stock_restante = inventario["stock_disponible"]
                mostrar("Pedido %s rechazado por falta de stock. Solicitado: %s; disponible: %s" % (
                    pedido["id"], cantidad, stock_restante))

        if despacho_confirmado:
            mostrar("Camión %s sale a ruta hacia %s" % (
                numero_camion, pedido["destino"]))
            time.sleep(random.uniform(0.5, 1.0))
            mostrar("Entrega %s completada en %s: %s unidades de %s. Stock restante: %s" % (
                pedido["id"], pedido["destino"], cantidad,
                pedido["producto"], stock_restante))


def centro_despacho(cola_pedidos):
    # Muestro los datos del proceso que administra el depósito
    mostrar("Proceso del centro de despacho iniciado")

    # Inventario compartido por los hilos de los camiones
    inventario = {"stock_disponible": 200}
    mostrar("Stock inicial del depósito: %s unidades" % inventario["stock_disponible"])

    # Creo los Locks para proteger la cola entre los hilos y el inventario compartido
    lock_cola = threading.Lock()
    lock_inventario = threading.Lock()

    # El semáforo permite que dos camiones carguen en simultáneo
    semaforo_bahias = threading.Semaphore(value=2)

    # ThreadPoolExecutor crea y administra hasta tres hilos trabajadores
    with concurrent.futures.ThreadPoolExecutor(
        max_workers=NUM_CAMIONES, thread_name_prefix="Camion"
    ) as grupo:
        tareas = []
        for numero_camion in range(1, NUM_CAMIONES + 1):
            tarea = grupo.submit(
                procesar_envio,
                numero_camion,
                cola_pedidos,
                lock_cola,
                lock_inventario,
                semaforo_bahias,
                inventario,
            )
            tareas.append(tarea)

        # result() espera el final de cada tarea y propaga cualquier error del hilo
        for tarea in tareas:
            tarea.result()

    with lock_inventario:
        mostrar("Jornada finalizada. Stock disponible: %s unidades" % (
            inventario["stock_disponible"]))


if __name__ == "__main__":
    # freeze_support permite iniciar procesos correctamente en Windows
    multiprocessing.freeze_support()

    # Muestro el nombre y PID del proceso maestro y los núcleos del equipo
    proceso_maestro = multiprocessing.current_process()
    mostrar("Proceso maestro: %s PID %s. Núcleos disponibles: %s" % (
        proceso_maestro.name,
        proceso_maestro.pid,
        multiprocessing.cpu_count(),
    ))

    # Queue es la cola compartida para transferir pedidos entre procesos
    cola_pedidos = multiprocessing.Queue()

    # Creo los procesos de recepción y despacho
    proceso_recepcion = multiprocessing.Process(
        name="Proceso-Recepcion",
        target=recepcion_pedidos,
        args=(cola_pedidos,),
    )
    proceso_despacho = multiprocessing.Process(
        name="Proceso-Despacho",
        target=centro_despacho,
        args=(cola_pedidos,),
    )

    # start() inicia ambos procesos de forma concurrente
    mostrar("Inicio los procesos de recepción y despacho")
    proceso_recepcion.start()
    proceso_despacho.start()

    # join() espera a que los dos procesos finalicen
    proceso_recepcion.join()
    proceso_despacho.join()
    mostrar("Procesos finalizados. Códigos de salida: recepción=%s despacho=%s" % (
        proceso_recepcion.exitcode, proceso_despacho.exitcode))

    # close() libera los recursos de los procesos ya finalizados y de la cola
    proceso_recepcion.close()
    proceso_despacho.close()
    cola_pedidos.close()
    cola_pedidos.join_thread()
    mostrar("Recursos liberados. Fin del programa")


# Guía breve para la defensa oral:
# 1. Process crea dos procesos independientes: recepción y centro de despacho.
# 2. Queue transfiere los pedidos y las señales FIN entre los procesos.
# 3. ThreadPoolExecutor administra tres hilos, uno por cada camión.
# 4. Lock evita que dos hilos retiren pedidos a la vez y protege el inventario.
# 5. Semaphore(value=2) limita a dos los camiones que ocupan las bahías.
# 6. start() inicia los procesos, join() espera que terminen y close() libera recursos.
# 7. Los mensajes muestran el proceso, el PID, el nombre del hilo y su identificador.