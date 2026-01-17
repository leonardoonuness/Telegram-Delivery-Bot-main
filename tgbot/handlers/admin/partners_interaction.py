# change order courier
from aiogram.dispatcher import FSMContext
from aiogram.types import CallbackQuery
from aiogram.types import Message, ReplyKeyboardRemove
from aiogram.utils import exceptions
from aiogram.utils.exceptions import MessageNotModified

from tgbot.handlers.admin.manage_bot import manage_bot
from tgbot.keyboards.default.admin.check_partner import check_partner
from tgbot.keyboards.default.admin.return_to_menu import return_to_menu
from tgbot.keyboards.inline.admin.partner import partner_kb
from tgbot.keyboards.inline.customer.pagination import get_pages_keyboard
from tgbot.services import Repo
from tgbot.states.admin.new_partner import NewPartner


async def generate_partner_data_message(partner_data, m: Message):
    if partner_data['ordersgroupid'] is not None:
        invite = await m.bot.create_chat_invite_link(chat_id=partner_data['ordersgroupid'])
        chat_link = invite['invite_link']
        orders_group = f'<a href="{chat_link}">Link</a>'
    else:
        orders_group = "Não configurado"

    if partner_data['couriersgroupid'] is not None:
        invite = await m.bot.create_chat_invite_link(chat_id=partner_data['couriersgroupid'])
        chat_link = invite['invite_link']
        couriers_group = f'<a href="{chat_link}">Link</a>'
    else:
        couriers_group = "Não configurado"

    if partner_data['eventsgroupid'] is not None:
        invite = await m.bot.create_chat_invite_link(chat_id=partner_data['eventsgroupid'])
        chat_link = invite['invite_link']
        events_group = f'<a href="{chat_link}">Link</a>'
    else:
        events_group = "Não configurado"

    message_to_send = f"""<b>Parceiro nº {partner_data['id']}</b>

🧑‍💼 <b>Informações gerais</b>:
Cidade: <code>{partner_data['city'].title()}</code>

💬 <b>Grupos:</b>
🛍 Pedidos: {orders_group}
🚚 Entregadores: {couriers_group}
🎃 Eventos: {events_group}

Ativo: {"❌ Não" if partner_data['working'] is False else "✅ Sim"}
🆔 Administrador: <a href="tg://user?id={partner_data['userid']}">Link para o perfil</a> """
    return message_to_send


async def add_partner(c: CallbackQuery, repo: Repo):
    await c.answer(text="Adicionando novo parceiro")
    await c.message.delete()
    admin_info = await repo.get_partner(userid=c.message.chat.id)
    if admin_info['main']:
        await c.message.answer(
            text="🏙️ Digite o nome da cidade do parceiro:",
            reply_markup=return_to_menu
        )
        await NewPartner.first()
    else:
        await c.message.answer(
            text="Você não tem acesso às funções de <b>administrador principal</b>!"
        )


async def partner_city(m: Message, repo: Repo, state: FSMContext):
    is_city_exists = await repo.is_partner_exists(city=m.text.lower())
    if is_city_exists:
        await m.answer(
            text="🚫 Já existe um parceiro com essa cidade <b>no banco de dados</b>.\n"
                 "Acesse o menu de gerenciamento de parceiros para mais detalhes."
        )
        await state.finish()
        await manage_bot(m, repo)
        return

    await state.update_data(city=m.text.lower())
    await m.answer(
        text="👑 Digite o ID do administrador:",
        reply_markup=return_to_menu
    )

    await NewPartner.next()


async def partner_id(m: Message, repo: Repo, state: FSMContext):
    if m.text.isdigit():
        is_partner_exists = await repo.is_partner_exists(userid=int(m.text))
        if is_partner_exists:
            await m.answer(
                text="🚫 Já existe um parceiro com esse ID <b>no banco de dados</b>.\n"
                     "Acesse o menu de gerenciamento de parceiros para mais detalhes."
            )
            await state.finish()
            await manage_bot(m, repo)
            return

        await state.update_data(admin_id=m.text)
        partner_data = await state.get_data()
        await m.answer(
            text=f"""<b>Confira os dados informados:</b>
        
👑 ID do administrador: <b>{partner_data['admin_id']}</b>
🏙 Cidade: <b>{partner_data['city'].title()}</b>
""",
            reply_markup=check_partner
        )
        await NewPartner.next()
    else:
        await m.answer(text="🚫 <b>Digite um ID válido</b>")


async def partner_choice(m: Message, repo: Repo, state: FSMContext):
    if m.text == "👌 Tudo certo":
        partner_data = await state.get_data()
        await repo.add_partner(userid=partner_data['admin_id'], city=partner_data['city'].lower())
        await state.finish()
        try:
            await m.bot.send_message(
                chat_id=partner_data['admin_id'],
                text=f"""
Olá, você foi nomeado <b>administrador da cidade {partner_data['city'].title()}!</b>
Use o comando /start para atualizar os dados."""
            )
            await m.answer(
                text=f"""Você adicionou um parceiro!
Cidade conectada: <b>{partner_data['city'].title()}</b>.
Administrador definido com ID <b>{partner_data['admin_id']}</b>.""",
                reply_markup=ReplyKeyboardRemove()
            )
        except exceptions.ChatNotFound:
            text = f"""<b>Você adicionou o parceiro, mas não foi possível notificá-lo!</b>\n
Envie ao parceiro o <a href="https://t.me/dostavka30rus_bot">link do bot</a> e peça para ativá-lo"""
            await m.answer(text=text, reply_markup=ReplyKeyboardRemove())
            await manage_bot(m, repo)

        partner_data = await repo.get_partner(city=partner_data['city'])
        await m.answer(text=await generate_partner_data_message(partner_data=partner_data, m=m))

        await manage_bot(m, repo)

    elif m.text == "🔄 Preencher novamente":
        await state.finish()
        await m.answer(
            text="🏙️ Digite o nome da cidade do parceiro:",
            reply_markup=return_to_menu
        )
        await NewPartner.first()

    elif m.text == "🏠 Voltar ao menu":
        await manage_bot(m, repo)


async def list_of_available_partners(m: Message, repo: Repo):
    partners_list = await repo.get_partners()
    await m.answer(
        text="🤝 Parceiros:",
        reply_markup=await get_pages_keyboard(key="partners", array=partners_list)
    )


async def show_chosen_page_partners(c: CallbackQuery, callback_data: dict, repo: Repo):
    partners_list = await repo.get_partners()
    current_page = int(callback_data.get("page"))

    try:
        await c.message.edit_reply_markup(
            await get_pages_keyboard(key="partners", array=partners_list, page=current_page)
        )
        await c.answer()
    except MessageNotModified:
        await c.answer(text="A página não foi alterada")


async def show_partner(c: CallbackQuery, callback_data: dict, repo: Repo):
    await c.answer()
    partner_userid = callback_data['partner_id']

    partner = await repo.get_partner(userid=partner_userid)
    answer_message = await generate_partner_data_message(partner_data=partner, m=c.message)

    await c.message.edit_text(
        text=answer_message,
        reply_markup=await partner_kb(partner_data=partner)
    )


async def partner_action(c: CallbackQuery, callback_data: dict, repo: Repo):
    action = callback_data['action']

    if action == "activate":
        await repo.change_partner_status(partner_userid=callback_data['partner_id'], status=True)
        await c.answer(text="Parceiro ativado")

    elif action == "deactivate":
        await repo.change_partner_status(partner_userid=callback_data['partner_id'], status=False)
        await c.answer(text="Parceiro desativado")

    elif action == "delete":
        partner_data = await repo.get_partner(userid=callback_data['partner_id'])
        await repo.delete_partner(userid=callback_data['partner_id'])
        await c.answer(text="Parceiro removido")

        try:
            await c.bot.send_message(
                chat_id=partner_data['userid'],
                text="<b>Sua cidade foi removida e seus privilégios de administrador foram revogados.</b>\n\n"
                     "<i>Se tiver dúvidas, entre em contato com o suporte técnico.</i>"
            )
            await c.message.edit_text(f"""
<b>Parceiro nº {partner_data['id']} removido</b>

🧑‍💼 <b>Informações gerais</b>:
Cidade: <code>{partner_data['city'].title()}</code>
Administrador: <a href="tg://user?id={partner_data['userid']}">Link para o perfil</a>

O parceiro foi notificado sobre a remoção.
""")
        except exceptions.ChatNotFound:
            await c.message.edit_text(f"""
<b>Parceiro nº {partner_data['id']} removido</b>

🧑‍💼 <b>Informações gerais</b>:
Cidade: <code>{partner_data['city'].title()}</code>
Administrador: <a href="tg://user?id={partner_data['userid']}">Link para o perfil</a>

O parceiro não recebeu a notificação (<i>bot não ativado</i>)
""")

        await list_of_available_partners(m=c.message, repo=repo)

    elif action == "to_partners":
        partners_list = await repo.get_partners()
        await c.message.edit_text(
            text="🤝 Parceiros:",
            reply_markup=await get_pages_keyboard(key="partners", array=partners_list)
        )


async def activate_partner(m: Message, repo: Repo):
    partner_data = await repo.get_partner(userid=m.chat.id)
    if partner_data['working'] is True:
        await m.answer(text="Nada mudou, o bot já está ativado.")
        return

    if partner_data['ordersgroupid'] is None or partner_data['couriersgroupid'] is None \
            or partner_data['eventsgroupid'] is None:
        await m.answer(
            "Você não pode ativar o bot enquanto os grupos necessários não estiverem configurados.\n"
            "Use o comando /setting_groups para mais informações."
        )
        return

    await repo.change_partner_status(partner_userid=m.chat.id, status=True)
    await m.answer(
        text="<b>Bot ativado!</b>\n\n"
             "Sua cidade aparecerá na etapa de cadastro e usuários antigos poderão criar pedidos."
    )
    await manage_bot(m, repo)


async def deactivate_partner(m: Message, repo: Repo):
    partner_data = await repo.get_partner(userid=m.chat.id)
    if partner_data['working'] is False:
        await m.answer(text="Nada mudou, o bot já está desativado.")
        return

    await repo.change_partner_status(partner_userid=m.chat.id, status=False)
    await m.answer(
        text="<b>Bot desativado!</b>\n\n"
             "Sua cidade não será exibida no cadastro e usuários antigos não poderão criar pedidos."
    )
    await manage_bot(m, repo)
