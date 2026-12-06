import rsa
def llave_publica():
    with open("public_key1.pem", "rb") as file:
        return rsa.PublicKey.load_pkcs1(file.read())
def llave_privada():
    with open("private_key1.pem", "rb") as file:
        return rsa.PrivateKey.load_pkcs1(file.read())
def firma_documento(documento_path, llave_privada):
    with open(documento_path, "rb") as file:
        contenido = file.read()
    # rsa.sign calcula el hash SHA-256 y lo firma
    firma = rsa.sign(contenido, llave_privada, 'SHA-256')
    with open("firma_documento.bin", "wb") as f:
        f.write(firma)
    print("Documento firmado correctamente.")
def verificar_firma(documento_path, llave_publica):
    try:
        with open(documento_path, "rb") as file:
            contenido = file.read()     
        with open("firma_documento.bin", "rb") as file_firma:
            firma = file_firma.read()  
        # rsa.verify devuelve el nombre del algoritmo de hash si es válido
        rsa.verify(contenido, firma, llave_publica)
        print("La firma es válida. El documento NO ha sido alterado.")
    except rsa.VerificationError:
        print("¡ATENCIÓN! La firma NO es válida. El documento ha sido alterado.")
    except FileNotFoundError:
        print("Error: No se encontró el archivo del documento o la firma.")
    except Exception as e:
        print(f"Error al verificar la firma: {e}")
if __name__ == "__main__":
    documento_path = "sunset.jpg"
    pub_key = llave_publica()
    priv_key = llave_privada()
    while True:
        print("\n===== MENÚ =====")
        print("1. Firmar documento")
        print("2. Verificar documento")
        print("3. Salir")
        opcion = input("Elige una opción: ")
        if opcion == "1":
            firma_documento(documento_path, priv_key)
        elif opcion == "2":
            verificar_firma(documento_path, pub_key)
        elif opcion == "3":
            print("Saliendo...")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")