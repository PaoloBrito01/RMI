# crypto_server.py
from cryptography.fernet import Fernet
import Pyro5.api

@Pyro5.api.expose
class CryptoRMI:
    def __init__(self):
        # Gera e mantém a chave no servidor
        self.key = Fernet.generate_key()
        self.cipher = Fernet(self.key)
        print("Servidor iniciado. Chave gerada e mantida em segurança.")

    def encrypt(self, message: str) -> str:
        # Criptografa a mensagem e devolve o texto cifrado
        token = self.cipher.encrypt(message.encode('utf-8'))
        return token.decode('utf-8')

    def decrypt(self, token: str) -> str:
        # Descriptografa o texto cifrado e devolve a mensagem original
        message = self.cipher.decrypt(token.encode('utf-8'))
        return message.decode('utf-8')

def main():
    daemon = Pyro5.api.Daemon()                                                # Cria o daemon Pyro
    ns = Pyro5.api.locate_ns()                                                 # Localiza o Name Server
    uri = daemon.register(CryptoRMI)                                           # Registra o objeto
    ns.register("CryptoService", uri)                                          # Registra o nome "CryptoService"
    print("Servidor registrado como 'CryptoService'. Aguardando chamadas...")
    daemon.requestLoop()

if __name__ == "__main__":
    main()
