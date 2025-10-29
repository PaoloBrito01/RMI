# crypto_client.py
import Pyro5.api

def main():
    # Localiza o Name Server
    ns = Pyro5.api.locate_ns()
    # Busca o serviço
    uri = ns.lookup("CryptoService")     
    # Cria o proxy remoto     
    crypto = Pyro5.api.Proxy(uri)             

    while True:
        print("\n1 - Criptografar mensagem")
        print("2 - Descriptografar mensagem")
        print("3 - Sair")
        opc = input("Escolha: ")

        if opc == "1":
            msg = input("Digite a mensagem: ")
            token = crypto.encrypt(msg)
            print("\nMensagem criptografada (copie apenas o texto entre aspas abaixo):")
            print(f'"{token}"')

        elif opc == "2":
            token = input("Digite o texto criptografado: ")
            msg = crypto.decrypt(token)
            print("\nMensagem original:\n", msg)
        elif opc == "3":
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main()
