from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

# 1. Generar la clave privada RSA
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048,
)

# 2. Guardar la clave privada en formato PEM (llave.key)
with open("llave.key", "wb") as f:
    f.write(
        private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.TraditionalOpenSSL, # O PKCS8
            encryption_algorithm=serialization.NoEncryption()
        )
    )

# 3. Guardar la clave pública (opcional, para referencia)
public_key = private_key.public_key()
with open("llave.pub", "wb") as f:
    f.write(
        public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
    )

print("Llaves creadas exitosamente: llave.key y llave.pub")