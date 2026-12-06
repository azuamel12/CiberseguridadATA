import socket
import ssl

HOST = '127.0.0.1'  # Escucha en todas las interfaces de red disponibles
PORT = 4000

contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
# Carga la llave privada y el certificado público del servidor
contexto.load_cert_chain(certfile='certificado.pem', keyfile='private.pem')

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
    # Permitir reutilizar la dirección/puerto rápidamente al reiniciar
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) 
    
    servidor.bind((HOST, PORT))
    servidor.listen(1)
    print(f"Esperando conexión segura del cliente TLS en el puerto {PORT}...")

    conexion, direccion = servidor.accept()
    print(f"Conexión entrante desde: {direccion}")

    try:
        with contexto.wrap_socket(conexion, server_side=True) as cliente:
            print('Conexión segura establecida. Versión TLS:', cliente.version())

            # Leer datos directamente del socket
            datos = cliente.recv(1024)
            if datos:
                mensaje = datos.decode('utf-8').strip()
                print("Mensaje del cliente:", mensaje)
    except Exception as e:
        print(f"Error durante la lectura/handshake: {e}")