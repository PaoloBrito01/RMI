# Atividade 03- RMI:

Este projeto tem como objetivo demonstrar a comunicação distribuída entre aplicações por meio do RMI (Remote Method Invocation) utilizando Python. A proposta consiste em criar um sistema cliente-servidor, onde os métodos localizados em uma máquina remota podem ser invocados por outra, como se estivessem sendo executados localmente.

### Instalando dependências:

Execute o seguinte comando para instalação da bibliotecas nescessária

```
pip install Pyro5 cryptography
```

## Executando o programa:

Execute a sequencia a seguir para a execução correta da aplicação:

Iniciar servidor de nomes:
```
python -m Pyro5.nameserver
```

Execução do servidor:
```
python crypto_server.py
```

Execução do cliente:
```
python crypto_client.py
```



