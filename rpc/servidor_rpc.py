"""
Actividad de Programación - Semana 5
Comunicación Distribuida con Sockets y RPC
Estudiante: Alonso - ID: 24-0473
Universidad Iberoamericana (UNIBE)

Aplicación 2: Servidor RPC (XML-RPC)
"""

import xmlrpc.server
import logging

# Configuración del logger
logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] %(levelname)s: %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger(__name__)

# Parámetros del servidor RPC
HOST = '127.0.0.1'
PORT = 8000

# ---------------------------------------------------------------------------
# Definición de funciones remotas
# ---------------------------------------------------------------------------

def calcular_cuadrado(numero: int) -> int:
    """
    Función remota que recibe un número entero y devuelve su cuadrado.

    Esta función es registrada en el servidor XML-RPC y puede ser invocada
    de forma transparente por cualquier cliente RPC, como si fuera una
    llamada local.

    Args:
        numero (int): Número entero del cual se calculará el cuadrado.

    Returns:
        int: El cuadrado del número recibido (numero ** 2).

    Raises:
        TypeError: Si el argumento no es un entero.
    """
    if not isinstance(numero, int):
        raise TypeError(f"Se esperaba un entero, se recibió: {type(numero).__name__}")

    resultado = numero ** 2
    logger.info(f"Llamada remota: calcular_cuadrado({numero}) = {resultado}")
    return resultado

# ---------------------------------------------------------------------------
# Inicialización del servidor
# ---------------------------------------------------------------------------

def iniciar_servidor_rpc():
    """
    Crea e inicia el servidor XML-RPC, registra las funciones remotas
    disponibles y queda en espera de llamadas entrantes.
    """
    # SimpleXMLRPCServer: implementación incluida en la biblioteca estándar de Python.
    # allow_none=True: permite que las funciones devuelvan None sin error.
    # logRequests=False: desactivamos el log interno para usar el nuestro.
    servidor = xmlrpc.server.SimpleXMLRPCServer(
        (HOST, PORT),
        allow_none=True,
        logRequests=False
    )

    # Registrar la función para que sea accesible de forma remota
    servidor.register_function(calcular_cuadrado, 'calcular_cuadrado')

    # Registrar funciones internas de introspección (list_methods, etc.)
    servidor.register_introspection_functions()

    logger.info(f"Servidor RPC escuchando en http://{HOST}:{PORT}")
    logger.info("Función disponible: calcular_cuadrado(numero) -> numero^2")
    logger.info("Presiona Ctrl+C para detener el servidor.")

    try:
        # Inicia el bucle de atención de peticiones (bloqueante)
        servidor.serve_forever()
    except KeyboardInterrupt:
        logger.info("Servidor RPC detenido por el usuario.")
    finally:
        servidor.server_close()

if __name__ == '__main__':
    iniciar_servidor_rpc()
