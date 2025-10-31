from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.backends import default_backend

class GestorClaves:
    def __init__(self):
        self.clave_privada = None
        self.clave_publica = None
    
    def generar_par_claves(self):
        try:
            self.clave_privada = rsa.generate_private_key(
                public_exponent=65537,
                key_size=2048,
                backend=default_backend()
            )
            self.clave_publica = self.clave_privada.public_key()
            return True, "Claves generadas correctamente"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def guardar_clave_publica(self, archivo):
        try:
            with open(archivo, 'wb') as f:
                f.write(self.clave_publica.public_bytes(
                    encoding=serialization.Encoding.PEM,
                    format=serialization.PublicFormat.SubjectPublicKeyInfo
                ))
            return True, "Clave pública guardada"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def guardar_clave_privada(self, archivo):
        try:
            with open(archivo, 'wb') as f:
                f.write(self.clave_privada.private_bytes(
                    encoding=serialization.Encoding.PEM,
                    format=serialization.PrivateFormat.PKCS8,
                    encryption_algorithm=serialization.NoEncryption()
                ))
            return True, "Clave privada guardada"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def cargar_clave_publica(self, archivo):
        try:
            with open(archivo, 'rb') as f:
                self.clave_publica = serialization.load_pem_public_key(
                    f.read(),
                    backend=default_backend()
                )
            return True, "Clave pública cargada"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def cargar_clave_privada(self, archivo):
        try:
            with open(archivo, 'rb') as f:
                self.clave_privada = serialization.load_pem_private_key(
                    f.read(),
                    password=None,
                    backend=default_backend()
                )
            self.clave_publica = self.clave_privada.public_key()
            return True, "Clave privada cargada"
        except Exception as e:
            return False, f"Error: {str(e)}"