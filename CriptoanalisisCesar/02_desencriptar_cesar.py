import matplotlib.pyplot as plt

def leer_archivo(nombre_archivo):
    with open(nombre_archivo, "r") as archivo:
        contenido = archivo.read()
        contenido_limpio = contenido.lower()
        contenido_limpio = contenido_limpio.replace(" ", "") 
        contenido_limpio = contenido_limpio.replace(" \n", "")
        contenido_limpio = contenido_limpio.replace(" \t", "") 
        contenido_limpio = contenido_limpio.replace("é", "e")
        contenido_limpio = contenido_limpio.replace("á", "a")  
        contenido_limpio = contenido_limpio.replace("í", "i")
        contenido_limpio = contenido_limpio.replace("ó", "o")
        # Se elimina el carácter & para no generar espacios falsos
        contenido_limpio = contenido_limpio.replace("&", "")
        return contenido_limpio

def contar_letras(contenido_limpio):
    diccionario = {}
    if contenido_limpio is None:
        return None
    for letra in contenido_limpio:
        if letra in diccionario:
            diccionario[letra] += 1
        else:
            diccionario[letra] = 1
    return diccionario

def graficar_frecuencias(frecuencias):
    if frecuencias is None:
        return 
    caracteres = list(frecuencias.keys())
    valores = list(frecuencias.values())
    plt.bar(caracteres, valores)
    plt.xlabel('Caracteres')
    plt.ylabel('Frecuencia')
    plt.title('Frecuencia de caracteres en el Archivo')
    plt.show()

def identifica_moda(frecuencias): 
    max_frecuencias = max(frecuencias.values())
    moda = [letra for letra, frecuencia in frecuencias.items() if frecuencia == max_frecuencias]
    return moda

#DESCIFRADO (Funciones del Cifrado César)
def desencriptar_cesar(mensaje_encriptado, llave):  
    texto_desencriptado = ""
    for letra in mensaje_encriptado:
        if letra != " ": 
            codigo_letra = ord(letra)
            nuevo_codigo = codigo_letra - int(llave)
            texto_desencriptado += chr(nuevo_codigo)
        else:
            texto_desencriptado += " "
    return texto_desencriptado

if __name__ == "__main__":
    # Paso A: Lectura y generación de gráfica
    nombre_archivo = input("Ingrese el nombre del archivo: ")
    archivo_limpio = leer_archivo(nombre_archivo)
    frecuencias = contar_letras(archivo_limpio)
    graficar_frecuencias(frecuencias)
    
    # Paso B: Identificación de la moda
    moda = identifica_moda(frecuencias)
    print("\nLa letra con mayor frecuencia (moda) es:", moda)

    # Paso C: Cálculo matemático de posibles llaves (Indicación del profesor)
    letra_mas_repetida = moda[0]
    llave_a = ord(letra_mas_repetida) - ord('a')
    llave_e = ord(letra_mas_repetida) - ord('e')

    print("Posible llave si la letra original era 'a':", llave_a)
    print("Posible llave si la letra original era 'e':", llave_e)

    # Paso D: Intentos de desencriptado
    print("\n--- INTENTOS DE DESCIFRADO ---")
    texto_intento_a = desencriptar_cesar(archivo_limpio, llave_a)
    print("Intento con llave A:", texto_intento_a)

    texto_intento_e = desencriptar_cesar(archivo_limpio, llave_e)
    print("Intento con llave E:", texto_intento_e)