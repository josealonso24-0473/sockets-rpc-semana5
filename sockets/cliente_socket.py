"""
Actividad de Programación - Semana 5
Comunicación Distribuida con Sockets y RPC
Estudiante: Alonso - ID: 24-0473
Universidad Iberoamericana (UNIBE)

Aplicación 1: Cliente Socket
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

# Parámetros de conexión (deben coincidir con el servidor)
HOST = '127.0.0.1'   # Dirección IP del servidor
PORT = 65432         # Puerto del servidor
BUFFER_SIZE = 1024   # Tamaño del buffer de recepción
ENCODING = 'utf-8'   # Codificación de caracteres

def enviar_mensaje(mensaje: str) -> str:
    """
    Establece una conexión TCP con el servidor, envía un mensaje
    y retorna la respuesta de confirmación recibida.

    Args:
        mensaje (str): Texto a enviar al servidor.

    Returns:
        str: Respuesta de confirmación del servidor.

    Raises:
        ConnectionRefusedError: Si el servidor no está disponible.
        socket.timeout: Si la conexión excede el tiempo límite.
    """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
        # Establecer tiempo límite de conexión (5 segundos)
        cliente.settimeout(5)

        logger.info(f"Conectando a {HOST}:{PORT} ...")
        cliente.connect((HOST, PORT))
        logger.info("Conexión exitosa.")

        # Enviar el mensaje codificado en bytes
        cliente.sendall(mensaje.encode(ENCODING))
        logger.info(f"Mensaje enviado: '{mensaje}'")

        # Esperar y recibir la respuesta del servidor
        respuesta_bytes = cliente.recv(BUFFER_SIZE)
        respuesta = respuesta_bytes.decode(ENCODING)
        logger.info(f"Confirmación recibida: '{respuesta}'")

        return respuesta

def main():
    """Punto de entrada: solicita un mensaje al usuario y lo envía al servidor."""
    print("=" * 55)
    print("  Cliente Socket - Comunicación Distribuida")
    print("  UNIBE | ID: 24-0473")
    print("=" * 55)

    mensaje = input("Ingresa el mensaje a enviar al servidor: ").strip()

    if not mensaje:
        print("[ERROR] El mensaje no puede estar vacío.")
        return

    try:
        respuesta = enviar_mensaje(mensaje)
        print(f"\n[OK] Respuesta del servidor:\n  {respuesta}\n")
    except ConnectionRefusedError:
        print(f"[ERROR] No se pudo conectar al servidor en {HOST}:{PORT}.")
        print("  Asegúrate de que el servidor está en ejecución.")
    except socket.timeout:
        print("[ERROR] Tiempo de espera agotado. El servidor no respondió.")
    except Exception as e:
        print(f"[ERROR] {e}")

if __name__ == '__main__':
    main()
