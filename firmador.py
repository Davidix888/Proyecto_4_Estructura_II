from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
import base64

class Firmador:
    def __init__(self, gestor_claves):
        self.gestor_claves = gestor_claves
    
    def firmar_texto(self, texto):
        if not self.gestor_claves.clave_privada:
            return False, "No hay clave privada"
        
        try:
            texto_bytes = texto.encode('utf-8')
            firma = self.gestor_claves.clave_privada.sign(
                texto_bytes,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )
            firma_b64 = base64.b64encode(firma).decode('utf-8')
            return True, firma_b64
        except Exception as e:
            return False, f"Error al firmar: {str(e)}"
    
    def verificar_firma(self, texto, firma_b64):
        if not self.gestor_claves.clave_publica:
            return False, "No hay clave pública"
        
        try:
            texto_bytes = texto.encode('utf-8')
            firma = base64.b64decode(firma_b64)
            
            self.gestor_claves.clave_publica.verify(
                firma,
                texto_bytes,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )
            return True, "✓ Firma VÁLIDA - Documento auténtico"
        except Exception as e:
            return False, f"✗ Firma INVÁLIDA - {str(e)}"