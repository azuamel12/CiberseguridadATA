import hashlib

texto = "Prueba de hash"
hashlib_fijo = hashlib.sha1(texto.encode('UTF-8')).hexdigest()
print("Texto Original: ", texto)
print("Hash SHA1: ", hashlib_fijo)
hashlib_fijo2=hashlib.sha256(texto.encode('UTF-8')).hexdigest()
print("Hash SHA256: ", hashlib_fijo2)

with open("proyecto/carpeta/flor.jpg", "rb") as file:
    Flor = file.read()
    hash_flor = hashlib.sha256(Flor).hexdigest()
    file.close()
print("Hash SHA256 de flor.jpg", hash_flor)