# Sistema de logística y distribución

## Presentación

Este proyecto simula una operación de logística y distribución. Un proceso recibe pedidos y los envía a una cola compartida; otro proceso coordina el despacho, donde tres camiones representados por hilos preparan y entregan los pedidos. El inventario y las bahías de carga se administran con mecanismos de sincronización para coordinar el trabajo concurrente.

## Objetivo

El objetivo es demostrar de forma práctica cómo combinar procesos y hilos en Python, y cómo utilizar una cola, bloqueos y un semáforo para comunicar tareas y proteger recursos compartidos. La simulación también permite observar cómo se organiza el despacho cuando varios trabajadores atienden pedidos al mismo tiempo.

## Requisitos

- Python 3.8 o superior.
- Git, para clonar el repositorio.
- No se necesitan paquetes externos: el programa utiliza únicamente la biblioteca estándar de Python.

Para comprobar que Python está instalado, abre una terminal y ejecuta:

```bash
python --version
```

En algunos equipos el comando disponible es `python3` en lugar de `python`.

## Obtener el proyecto

Clona el repositorio reemplazando `USUARIO` y `REPOSITORIO` por los datos de GitHub:

```bash
git clone https://github.com/USUARIO/REPOSITORIO.git
cd REPOSITORIO
```

El archivo que ejecuta la simulación es `logistica_distribuida.py`, ubicado en la raíz del proyecto.

## Ejecutar

Desde esa carpeta, ejecuta:

**Windows (PowerShell o Símbolo del sistema):**

```powershell
python .\logistica_distribuida.py
```

**macOS o Linux:**

```bash
python3 logistica_distribuida.py
```

El programa inicia un proceso de recepción y otro de despacho. El despacho administra tres camiones concurrentes, y muestra en la terminal los pedidos recibidos, preparados y entregados, además de información de los procesos e hilos.

## Resultado esperado

La ejecución dura unos segundos. Los mensajes pueden aparecer en distinto orden y la duración puede variar entre ejecuciones, porque la simulación introduce pausas aleatorias y los procesos e hilos se ejecutan concurrentemente. El inventario comienza con 200 unidades; los pedidos que no puedan cubrirse con el stock disponible se informan como rechazados.

## Solución de problemas

- Si `python` no se reconoce, instala Python 3.8 o superior y habilita la opción para agregar Python al `PATH`. En macOS o Linux, prueba con `python3`.
- Si aparece un error indicando que no se encuentra `logistica_distribuida.py`, verifica que la terminal esté en la carpeta raíz del repositorio (la carpeta que contiene este archivo y el script).
- No hace falta ejecutar `pip install`: el proyecto no requiere dependencias externas.
