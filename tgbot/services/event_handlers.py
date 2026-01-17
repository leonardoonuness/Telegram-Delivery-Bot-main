from datetime import datetime

from aiogram.types import Message

from tgbot.services.repository import Repo

events_chat = "-590150488"
now = datetime.now()


# clientes
async def new_customer(m: Message, customer_data, customer_id: int):
    event_message = f"""<b>Conta de cliente nº{customer_id} registrada</b>

<b>👨‍💻 Dados da conta:</b>
Tipo: <code>{customer_data['type']}</code>
Nome: <code>{customer_data['name']}</code>
Endereço: <code>{customer_data['address']}</code>
Telefone: {customer_data['number']}

<i>Data: {now.hour}:{now.minute} {now.day}.{now.month}.{now.year}</i>"""

    await m.bot.send_message(
        chat_id=events_chat,
        text=event_message
    )


async def customer_changed_profile_data(m: Message, customer_id: int, customer_state_data, repo: Repo):
    customer_db_data = await repo.get_customer(userid=customer_id)
    if customer_state_data['choice'] == "name":
        changed_type = "Nome"
    elif customer_state_data['choice'] == "address":
        changed_type = "Endereço"
    else:
        changed_type = "Telefone"
    event_message = f"""<b>Cliente nº{customer_db_data['id']} alterou dados pessoais</b>

Tipo de dado: {changed_type}
Alteração:
<b>{customer_db_data[customer_state_data['choice']]}</b> → <b>{customer_state_data['new_info']}</b>

<i>Data: {now.hour}:{now.minute} {now.day}.{now.month}.{now.year}</i>"""

    await m.bot.send_message(
        chat_id=events_chat,
        text=event_message
    )


async def customer_delete_profile(m: Message, customer_data):
    event_message = f"""<b>Cliente nº{customer_data['id']} removido.</b>

<b>👨‍💻 Dados da conta:</b>
Nome: <i>{customer_data['name']}</i>
Endereço: <i>{customer_data['address']}</i>
Telefone: {customer_data['number']}

<i>Data: {now.hour}:{now.minute} {now.day}.{now.month}.{now.year}</i>"""

    await m.bot.send_message(
        chat_id=events_chat,
        text=event_message
    )


# entregador
async def new_courier(m: Message, courier_data):
    event_message = f"""<b>Entregador nº{courier_data['id']} registrado</b>

<b>👨‍💻 Dados da conta:</b>
Nome: {courier_data['name']}
Cidade: {courier_data['city'].title()}
Telefone: {courier_data['number']}

<i>Data: {now.hour}:{now.minute} {now.day}.{now.month}.{now.year}</i>"""

    await m.bot.send_message(
        chat_id=events_chat,
        text=event_message
    )


async def courier_delete_profile(m: Message, courier_data):
    event_message = f"""<b>Entregador nº{courier_data['id']} removido.</b>"""

    await m.bot.send_message(
        chat_id=events_chat,
        text=event_message
    )
