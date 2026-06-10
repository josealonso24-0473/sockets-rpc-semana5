"""
Actividad de Programación - Semana 5
Comunicación Distribuida con Sockets y RPC
Estudiante: Alonso - ID: 24-0473
Universidad Iberoamericana (UNIBE)

Aplicación 1: Servidor Socket
"""

import socket
import logging

# Configuración del logger
logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] %(levelname)s: %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger(__name__)

# Parámetros de configuración
HOST = '127.0.0.1'   # Dirección IP del servidor (localhost)
PORT = 65432         # Puerto de escucha (>1024 para no requerir privilegios)
BUFFER_SIZE = 1024   # Tamaño del buffer de recepción en bytes
ENCODING = 'utf-8'   # Codificación de caracteres

def iniciar_servidor():
    """
    Inicia el servidor TCP y queda en espera de conexiones entrantes.
    Por cada conexión recibida, lee el mensaje del cliente y envía
    un mensaje de confirmación.
    """
    # socket.AF_INET  = familia IPv4
    # socket.SOCK_STREAM = protocolo TCP orientado a conexión
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        # Permite reutilizar la dirección inmediatamente tras reiniciar el servidor
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        # Asociar el socket a la dirección y puerto especificados
        servidor.bind((HOST, PORT))

        # Poner el socket en modo de escucha (máx. 5 conexiones en cola)
        servidor.listen(5)
        logger.info(f"Servidor escuchando en {HOST}:{PORT} ...")

        while True:
            try:
                # Bloquea hasta recibir una conexión entrante
                conn, addr = servidor.accept()
                logger.info(f"Conexión establecida desde {addr}")

                with conn:
                    # Leer el mensaje enviado por el cliente
                    datos = conn.recv(BUFFER_SIZE)
                    if not datos:
                        logger.warning("Se recibió una conexión vacía.")
                        continue

                    mensaje_recibido = datos.decode(ENCODING)
                    logger.info(f"Mensaje recibido: '{mensaje_recibido}'")

                    # Construir y enviar la respuesta de confirmación
                    respuesta = f"[SERVIDOR] Mensaje recibido correctamente: '{mensaje_recibido}'"
                    conn.sendall(respuesta.encode(ENCODING))
                    logger.info("Respuesta enviada al cliente.")

            except KeyboardInterrupt:
                logger.info("Servidor detenido por el usuario.")
                break
            except Exception as e:
                logger.error(f"Error al procesar conexión: {e}")

if __name__ == '__main__':
    iniciar_servidor()
