def encriptar(texto, clave):
    resultado = ""
    clave_repetida = (clave * (len(texto) // len(clave) + 1))[:len(texto)]
    for i in range(len(texto)):
        if texto[i].isalpha():
            desplazamiento = ord(clave_repetida[i].lower()) - ord('a')
            if texto[i].isupper():
                resultado += chr((ord(texto[i]) - ord('A') + desplazamiento) % 26 + ord('A'))
            else:
                resultado += chr((ord(texto[i]) - ord('a') + desplazamiento) % 26 + ord('a'))
        else:
            resultado += texto[i]
    return resultado
def desencriptar(texto, clave):
    resultado = ""
    clave_repetida = (clave * (len(texto) // len(clave) + 1))[:len(texto)]
    for i in range(len(texto)):
        if texto[i].isalpha():
            desplazamiento = ord(clave_repetida[i].lower()) - ord('a')
            if texto[i].isupper():
                resultado += chr((ord(texto[i]) - ord('A') - desplazamiento) % 26 + ord('A'))
            else:
                resultado += chr((ord(texto[i]) - ord('a') - desplazamiento) % 26 + ord('a'))
        else:
            resultado += texto[i]
    return resultado
if __name__ == '__main__':
    opcion = ""
    while opcion != "3":
        print("\n--- MENÚ DE OPCIONES ---")
        print("1.- Encriptar")
        print("2.- Desencriptar")
        print("3.- Salir")
        opcion = input("Selecciona una opción: ")
        if opcion == "1":
            mensaje = input("Dame el mensaje a encriptar: ")
            clave = input("Dame la clave de encriptamiento: ")
            print("Mensaje encriptado:", encriptar(mensaje, clave))
        elif opcion == "2":
            mensaje = input("Dame el mensaje a desencriptar: ")
            clave = input("Dame la clave de desencriptamiento: ")
            print("Mensaje desencriptado:", desencriptar(mensaje, clave))
        elif opcion == "3":
            print("¡Hasta luego!")  
        else:
            print("Opción inválida. Intenta de nuevo.")