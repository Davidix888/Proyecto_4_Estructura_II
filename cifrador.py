from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
import base64

class Cifrador:
    def __init__(self, gestor_claves):
        self.gestor_claves = gestor_claves
    
    def cifrar_texto(self, texto):
        if not self.gestor_claves.clave_publica:
            return False, "No hay clave pública"
        
        try:
            texto_bytes = texto.encode('utf-8')
            texto_cifrado = self.gestor_claves.clave_publica.encrypt(
                texto_bytes,
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None
                )
            )
            texto_cifrado_b64 = base64.b64encode(texto_cifrado).decode('utf-8')
            return True, texto_cifrado_b64
        except Exception as e:
            return False, f"Error al cifrar: {str(e)}"
    
    def descifrar_texto(self, texto_cifrado_b64):
        if not self.gestor_claves.clave_privada:
            return False, "No hay clave privada"
        
        try:
            texto_cifrado = base64.b64decode(texto_cifrado_b64)
            texto_descifrado = self.gestor_claves.clave_privada.decrypt(
                texto_cifrado,
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None
                )
            )
            return True, texto_descifrado.decode('utf-8')
        except Exception as e:
            return False, f"Error al descifrar: {str(e)}"