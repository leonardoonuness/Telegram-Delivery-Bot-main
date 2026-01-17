# alterar courier do pedido
from aiogram.dispatcher import FSMContext
from aiogram.types import CallbackQuery
from aiogram.types import Message, ReplyKeyboardRemove
from aiogram.utils import exceptions
from aiogram.utils.exceptions import MessageNotModified

from tgbot.handlers.admin.manage_bot import manage_bot
from tgbot.handlers.admin.start import start
from tgbot.keyboards.default.admin.check_manager import check_manager
from tgbot.keyboards.default.admin.return_to_menu import return_to_menu
from tgbot.keyboards.inline.admin.manager import manager_kb
from tgbot.keyboards.inline.customer.pagination import get_pages_keyboard
from tgbot.services import Repo
from tgbot.states.admin.new_manager import NewManager


async def generate_manager_data_message(manager_data):
    message_to_send = f"""<b>Gerente nº {manager_data['id']}</b>

🧑‍💼 <b>Informações gerais</b>:
Nome completo: <code>{manager_data['name']}</code>
Cidade: <code>{manager_data['city'].title()}</code>
Número: {manager_data['number']}

Perfil: <a href="tg://user?id={manager_data['userid']}">Link para o perfil</a> """

    return message_to_send


async def add_manager(c: CallbackQuery):
    await c.answer(text="Adicionando novo gerente")
    await c.message.delete()
    await c.message.answer(
        text="🆔 Digite o ID do gerente (/id):",
        reply_markup=return_to_menu
    )
    await NewManager.first()


async def manager_id(m: Message, repo: Repo, state: FSMContext):
    if m.text.isdigit():
        is_manager_exists = await repo.is_courier_exists(userid=m.text)
        if is_manager_exists:
            await m.answer(
                text="🚫 Este gerente já está registrado.\n"
                     "Vá até o menu de gerenciamento de gerentes para mais informações."
            )
            await state.finish()
            await manage_bot(m, repo)
            return
        await state.update_data(manager_id=m.text)
        await m.answer(
            text="👨‍💼 Digite o nome completo do gerente:",
            reply_markup=return_to_menu
        )

        await NewManager.next()
    else:
        await m.answer(text="🚫 <b>Digite um ID válido</b>")


async def manager_fio(m: Message, state: FSMContext):
    await state.update_data(fio=m.text)
    await m.answer(
        text="📱️ Digite o <b>número de telefone</b> do gerente (começando com +7):"
    )

    await NewManager.next()


async def manager_number(m: Message, state: FSMContext):
    await state.update_data(number=m.text)
    manager_data = await state.get_data()

    await m.answer(
        text=f"""Verifique os dados informados:

👨‍💼 Nome completo: <b>{manager_data['fio']}</b>
📱 Número: <b>{manager_data['number']}</b>
🆔 Perfil do gerente: <a href="tg://user?id={manager_data['manager_id']}">Link para o perfil</a> 
""",
        reply_markup=check_manager
    )
    await NewManager.next()


async def manager_choice(m: Message, repo: Repo, state: FSMContext):
    if m.text == "👌 Tudo correto":
        partner_data = await repo.get_partner(userid=m.from_user.id)
        city = partner_data['city']
        manager_data = await state.get_data()
        await repo.add_manager(
            userid=manager_data['manager_id'],
            name=manager_data['fio'],
            city=city,
            number=manager_data['number']
        )
        await state.finish()
        try:
            await m.bot.send_message(
                chat_id=manager_data['manager_id'],
                text=f"""
Olá, você foi designado como <b>gerente da cidade {partner_data['city'].title()}!</b>
Use o comando /start para atualizar seus dados."""
            )
            await m.answer(
                text=f"""Você adicionou um gerente!

{await generate_manager_data_message(manager_data)}

O gerente já recebeu a notificação da sua nomeação.""",
                reply_markup=ReplyKeyboardRemove()
            )
        except exceptions.ChatNotFound:
            await m.answer(
                text=f"""<b>Você adicionou o gerente, mas não foi possível notificá-lo!</b>\n
Envie ao gerente o <a href="https://t.me/dostavka30rus_bot">link do bot</a> e peça para ativá-lo""",
                reply_markup=ReplyKeyboardRemove()
            )
            await manage_bot(m, repo)

    elif m.text == "🔄 Preencher novamente":
        await state.finish()
        await m.answer(
            text="🆔 Digite o ID do gerente (/id):",
            reply_markup=return_to_menu
        )
        await NewManager.first()

    elif m.text == "🏠 Voltar ao menu":
        await start(m, repo, state)


async def list_of_available_managers(m: Message, repo: Repo):
    partner_data = await repo.get_partner(userid=m.chat.id)
    managers_list = await repo.get_managers_list(city=partner_data['city'])
    await m.answer(
        text="👨‍💼 Gerentes:",
        reply_markup=await get_pages_keyboard(key="managers", array=managers_list)
    )


async def show_chosen_page_managers(c: CallbackQuery, callback_data: dict, repo: Repo):
    partner_data = await repo.get_partner(userid=c.message.chat.id)
    managers_list = await repo.get_managers_list(city=partner_data['city'])
    current_page = int(callback_data.get("page"))

    try:
        await c.message.edit_reply_markup(
            await get_pages_keyboard(key="managers", array=managers_list, page=current_page)
        )
        await c.answer()
    except MessageNotModified:
        await c.answer(text="A página não foi alterada")


async def show_manager(c: CallbackQuery, callback_data: dict, repo: Repo):
    await c.answer()
    manager_userid = callback_data['manager_id']

    manager = await repo.get_manager(userid=manager_userid)
    answer_message = await generate_manager_data_message(manager_data=manager)
    await c.message.edit_text(
        text=answer_message,
        reply_markup=await manager_kb(manager_data=manager)
    )


async def manager_action(c: CallbackQuery, callback_data: dict, repo: Repo):
    action = callback_data['action']
    if action == "delete":
        manager_data = await repo.get_manager(userid=callback_data['manager_id'])
        await repo.delete_manager(userid=callback_data['manager_id'])
        await c.answer(text="Gerente removido")
        try:
            await c.bot.send_message(
                chat_id=manager_data['userid'],
                text="<b>Seus privilégios de gerente foram removidos.</b>\n\n"
                     "<i>Se tiver dúvidas, entre em contato com a unidade da sua cidade.</i>"
            )
            await c.message.edit_text(f"""
<b>Gerente nº {manager_data['id']} removido</b>

👨‍💼 Nome completo: <b>{manager_data['name']}</b>
📱 Número: <b>{manager_data['number']}</b>
🆔 Perfil do gerente: <a href="tg://user?id={manager_data['userid']}">Link para o perfil</a>

""")
        except exceptions.ChatNotFound:
            await c.message.edit_text(f"""
<b>Gerente nº {manager_data['id']} removido</b>

👨‍💼 Nome completo: <b>{manager_data['name']}</b>
📱 Número: <b>{manager_data['number']}</b>
🆔 Perfil do gerente: <a href="tg://user?id={manager_data['userid']}">Link para o perfil</a>

""")

        await list_of_available_managers(m=c.message, repo=repo)

    elif action == "to_managers":
        await c.answer()
        partner_data = await repo.get_partner(userid=c.message.chat.id)
        managers_list = await repo.get_managers_list(city=partner_data['city'])
        await c.message.edit_text(
            text="👨‍💼 Gerentes:",
            reply_markup=await get_pages_keyboard(key="managers", array=managers_list)
        )
