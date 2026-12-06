import os
import rsa
from flask import Flask, render_template, request

app = Flask(__name__)

# Configurar el límite de tamaño para archivos subidos (64 MB)
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024

# Directorio base del script (appweb)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Si tus claves .pem están en la carpeta padre ('carpeta'), subimos un nivel con '..'
# Nota: Si mueves las llaves dentro de 'appweb', elimina el '..' de las rutas.
PUB_KEY_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "public_key1.pem"))
PRIV_KEY_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "private_key1.pem"))
FIRMA_PATH = os.path.join(BASE_DIR, "firma_documento.bin")


def cargar_llaves():
    with open(PUB_KEY_PATH, "rb") as file:
        pub_key = rsa.PublicKey.load_pkcs1(file.read())
    with open(PRIV_KEY_PATH, "rb") as file:
        priv_key = rsa.PrivateKey.load_pkcs1(file.read())
    return pub_key, priv_key


@app.route('/', methods=['GET', 'POST'])
def index():
    mensaje = None
    tipo_alerta = None
    contenido_texto = ""
    nombre_archivo = ""

    if request.method == 'POST':
        # 1. Leer archivo subido o del textarea
        if 'archivo' in request.files and request.files['archivo'].filename != '':
            archivo = request.files['archivo']
            nombre_archivo = archivo.filename
            contenido_bytes = archivo.read()
            contenido_texto = contenido_bytes.decode('utf-8', errors='ignore')
        else:
            contenido_texto = request.form.get('contenido_texto', '')
            nombre_archivo = request.form.get('nombre_archivo', 'documento.txt')
        pub_key, priv_key = cargar_llaves()

        # 2. Acción: FIRMAR DOCUMENTO
        if 'firmar' in request.form:
            contenido_bytes = contenido_texto.encode('utf-8')
            firma = rsa.sign(contenido_bytes, priv_key, 'SHA-256')

            with open(FIRMA_PATH, "wb") as f:
                f.write(firma)

            mensaje = "Documento firmado correctamente."
            tipo_alerta = "success"

        # 3. Acción: VERIFICAR DOCUMENTO
        elif 'verificar' in request.form:
            try:
                contenido_bytes = contenido_texto.encode('utf-8')

                with open(FIRMA_PATH, "rb") as f_firma:
                    firma = f_firma.read()

                rsa.verify(contenido_bytes, firma, pub_key)

                mensaje = "La firma es válida. El documento NO ha sido alterado."
                tipo_alerta = "success"

            except rsa.VerificationError:
                mensaje = "¡ATENCIÓN! La firma NO es válida. El documento ha sido alterado."
                tipo_alerta = "danger"

            except FileNotFoundError:
                mensaje = "Error: No se encontró la firma previa. Debes firmar el documento primero."
                tipo_alerta = "warning"
            except Exception as e:
                mensaje = f"Error al verificar la firma: {e}"
                tipo_alerta = "danger"
    return render_template('index.html',
                           mensaje=mensaje,
                           tipo_alerta=tipo_alerta,
                           contenido_texto=contenido_texto,
                           nombre_archivo=nombre_archivo)
if __name__ == '__main__':
    app.run(debug=True)