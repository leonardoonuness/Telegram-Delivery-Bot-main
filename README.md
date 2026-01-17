# Sistema CRM para serviço de courier

[![made-with-python](https://img.shields.io/badge/Made%20with-Python-1f425f.svg)](https://www.python.org/)
[![time tracker](https://wakatime.com/badge/github/AuthFailed/Telegram-Delivery-Bot.svg)](https://wakatime.com/badge/github/AuthFailed/Telegram-Delivery-Bot)

## Instalação

1. Clone este repositório  
   ```sh https://github.com/AuthFailed/Telegram-Delivery-Bot```
2. Instale e execute o servidor Redis
3. Instale e execute o servidor PostgreSQL
4. Instale as dependências com o comando `pip install -r requirements.txt`
5. Crie e configure o arquivo `bot.ini` seguindo o exemplo do arquivo [bot.ini.example](./tgbot/bot.ini.example)
6. Inicie o bot como um serviço a partir da pasta `systemd` ou com o comando `python bot.py`

## O que o bot faz?

- [X] Registro
    - [X] Como pessoa física
    - [X] Como empresa
    - [X] Como courier
- [X] Sistema de funções
    - [X] Administrador
    - [X] Parceiro
    - [X] Gerente
    - [X] Courier
    - [X] Cliente
- [X] Sistema de pedidos
    - [X] Criação de pedido
    - [X] Alteração e acompanhamento do status do pedido
    - [X] Atribuição de courier ao pedido
- [X] Sistema de perfis
    - [X] Para o parceiro: Acesso à gestão da sua cidade (gerentes, couriers, grupos)
    - [X] Para o cliente: Informações sobre seus pedidos, possibilidade de alterar dados pessoais, exclusão do perfil
    - [X] Para o courier: Informações sobre os pedidos assumidos, possibilidade de alterar o status para 'Ocupado', 'Livre' e 'Em entrega'
- [X] Log de eventos
    - [X] Todos os logs são gravados não apenas no servidor, mas também em um chat separado no Telegram

