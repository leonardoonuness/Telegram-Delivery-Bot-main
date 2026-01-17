from aiogram.dispatcher import FSMContext
from aiogram.types import Message, ReplyKeyboardRemove
from aiogram.utils.exceptions import BadRequest

from tgbot.services.repository import Repo


async def start(m: Message, repo: Repo, state: FSMContext = None):
    if state is not None:
        await state.finish()

    await m.answer(
        text=f"Olá, <b>gerente</b>!\n"
             f"Você ainda não tem um menu pessoal, mas já pode usar alguns comandos: /cliente, /pedido e /entregador",
        reply_markup=ReplyKeyboardRemove()
    )
    manager_data = await repo.get_manager(userid=m.chat.id)
    city_data = await repo.get_partner(city=manager_data['city'])

    message_to_send = "Todas as informações necessárias para o trabalho você encontrará nos seguintes chats:\n"
    if city_data['ordersgroupid'] is not None:
        try:
            orders_group_link = await m.bot.create_chat_invite_link(
                chat_id=city_data['ordersgroupid'], member_limit=1
            )
            message_to_send += f'• <a href="{orders_group_link["invite_link"]}">Chat de pedidos</a>\n'
        except BadRequest:
            await m.bot.send_message(
                chat_id=city_data['userid'],
                text=f"O novo gerente nº{manager_data['id']} não conseguiu obter o link do chat de pedidos."
            )
            await m.answer(
                text="Eu tentei te convidar para o chat de pedidos, mas não tenho permissões suficientes. "
                     "Já informei o administrador."
            )
    if city_data['couriersgroupid'] is not None:
        try:
            couriers_group_link = await m.bot.create_chat_invite_link(
                chat_id=city_data['couriersgroupid'], member_limit=1
            )
            message_to_send += f'• <a href="{couriers_group_link["invite_link"]}">Chat de solicitações de entregadores</a>\n'
        except BadRequest:
            await m.bot.send_message(
                chat_id=city_data['userid'],
                text=f"O novo gerente nº{manager_data['id']} não conseguiu obter o link do chat de solicitações de entregadores."
            )
            await m.answer(
                text="Eu tentei te convidar para o chat de entregadores, mas não tenho permissões suficientes. "
                     "Já informei o administrador."
            )
    if city_data['eventsgroupid'] is not None:
        try:
            events_group_link = await m.bot.create_chat_invite_link(
                chat_id=city_data['eventsgroupid'], member_limit=1
            )
            message_to_send += f'• <a href="{events_group_link["invite_link"]}">Chat de eventos</a>\n'
        except BadRequest:
            await m.bot.send_message(
                chat_id=city_data['userid'],
                text=f"O novo gerente nº{manager_data['id']} não conseguiu obter o link do chat de eventos."
            )
            await m.answer(
                text="Eu tentei te convidar para o chat de eventos, mas não tenho permissões suficientes. "
                     "Já informei o administrador."
            )
    await m.answer(text=message_to_send)
