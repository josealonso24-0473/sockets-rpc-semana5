"""
Actividad de Programación - Semana 5
Comunicación Distribuida con Sockets y RPC
Estudiante: Alonso - ID: 24-0473
Universidad Iberoamericana (UNIBE)

Aplicación 2: Cliente RPC (XML-RPC)
"""

import xmlrpc.client
import logging

# Configuración del logger
logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] %(levelname)s: %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger(__name__)

# Dirección del servidor RPC
SERVER_URL = 'http://127.0.0.1:8000'

def obtener_cuadrado(numero: int) -> int:
    """
    Conecta con el servidor RPC y llama de forma remota a la función
    'calcular_cuadrado', devolviendo el resultado al cliente.

    La llamada remota es transparente: desde el código del cliente se
    invoca como si fuera una función local (proxy.calcular_cuadrado(n)).

    Args:
        numero (int): Número entero cuyo cuadrado se quiere calcular.

    Returns:
        int: Resultado de la operación numero ** 2, calculado en el servidor.

    Raises:
        xmlrpc.client.Fault: Si el servidor devuelve un error de ejecución.
        ConnectionRefusedError: Si el servidor no está disponible.
    """
    # ServerProxy actúa como un "proxy" que redirige las llamadas al servidor
    with xmlrpc.client.ServerProxy(SERVER_URL) as proxy:
        logger.info(f"Llamando a calcular_cuadrado({numero}) en el servidor...")
        resultado = proxy.calcular_cuadrado(numero)
        logger.info(f"Resultado recibido del servidor: {resultado}")
        return resultado

def solicitar_entero(prompt: str) -> int:
    """
    Solicita al usuario un número entero, repitiendo hasta que sea válido.

    Args:
        prompt (str): Texto mostrado al usuario.

    Returns:
        int: Número entero ingresado por el usuario.
    """
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("[ERROR] Entrada inválida. Por favor ingresa un número entero.")

def main():
    """Punto de entrada: solicita un número al usuario y obtiene su cuadrado via RPC."""
    print("=" * 55)
    print("  Cliente RPC - Comunicación Distribuida")
    print("  UNIBE | ID: 24-0473")
    print("=" * 55)

    numero = solicitar_entero("Ingresa un número entero: ")

    try:
        cuadrado = obtener_cuadrado(numero)
        print(f"\n[OK] El cuadrado de {numero} es: {cuadrado}\n")
    except ConnectionRefusedError:
        print(f"[ERROR] No se pudo conectar al servidor RPC en {SERVER_URL}.")
        print("  Asegúrate de que servidor_rpc.py está en ejecución.")
    except xmlrpc.client.Fault as fault:
        print(f"[ERROR RPC] {fault.faultString}")
    except Exception as e:
        print(f"[ERROR] {e}")

if __name__ == '__main__':
    main()
