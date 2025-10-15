# Controle de veículos

Projeto desenvolvido com objetivo de gerenciar de forma eficiente um grande volume de veículos.
O mesmo conta com uma área web administrativa destinada à criação e controle de uma ampla quantidade de registros, além de uma interface voltada para uso do cliente.

Para tornar a solução ainda mais completa, o sistema inclui uma assistente virtual acessível via terminal.

## Tecnologia e bibliotecas

- [Python 3.11](https://www.python.org/downloads/release/python-3110/)
- Django
- Faker
- Mimesis
- SQLite

## Instalações
Está sendo utilizado o banco de dados SQLite, que já vem pré-configurado no Django. Caso deseje acompanhar as tabelas visualmente, basta instalar o [DB Browser SQLite](https://sqlitebrowser.org/dl/).

```bash
pip install -r requirements.txt
```

## Área do cliente ou criação de veículos
Após executar o comando, basta clicar no botão “Área do Cliente” ou "Criação de veículos", e você será redirecionado automaticamente.
```bash
    python manage.py runserver
```

## Agente virtual
Ao executar o comando indicado, a assistente virtual Márcia dará as boas-vindas. Em seguida, basta interagir informando modelo, marca, ano, motorização, combustível, cor, quilometragem, transmissão e valores desejados.
```bash
    python manage.py test --keepdb virtual_agent.services
```

## Ambiente de teste
Para a realização dos testes, basta configurar o ambiente de debug e definir os breakpoints nos arquivos indicados a seguir:

- Create_vehicle - [tests.py](create_vehicle%2Ftests.py)
![img_1.png](img_1.png)


- Virtual_agent - [services.py](virtual_agent%2Fservices.py)
![img_2.png](img_2.png)

## Docker
Para executar o projeto utilizando o Docker, basta usar os comandos abaixo:

Obs: Lembre-se de atualizar o nome da imagem e o nome do contêiner no arquivo [Docker-compose.yml](Docker-compose.yml). Se for enviar para o repositório e necessário atualizar o nome da Tag de acordo com o nome da imagem criada, no arquivo: [push.sh](push.sh).
```bash
    ./run.sh
```

```bash
    ./push.sh
```
