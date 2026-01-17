# alterar pedido do courier
from aiogram import types
from aiogram.dispatcher import FSMContext
from aiogram.types import CallbackQuery
from aiogram.types import Message, ReplyKeyboardRemove
from aiogram.utils import exceptions
from aiogram.utils.exceptions import MessageNotModified

from tgbot.handlers.admin.manage_bot import manage_bot
from tgbot.keyboards.default.admin.check_courier import check_courier
from tgbot.keyboards.default.admin.return_to_menu import return_to_menu
from tgbot.keyboards.inline.admin.courier import courier_kb
from tgbot.keyboards.inline.customer.pagination import get_pages_keyboard
from tgbot.services import Repo
from tgbot.states.admin.new_courier import NewCourier


async def generate_courier_data_message(courier_data, orders):
    answer_message = f"""<b>🔎 Informações do courier nº {courier_data["id"]}</b>

🧑‍💼 Nome completo: <code>{courier_data['name']}</code>
⏳ Status: <code>{courier_data['status']}</code>
📱 Número de telefone: {courier_data['number']}

📦 Pedidos assumidos: {len(orders)}
🆔 Perfil: <a href="tg://user?id={courier_data['id']}">Link para o perfil</a> """

    return answer_message


async def add_courier(c: CallbackQuery):
    await c.answer(text="Adicionando novo courier")
    await c.message.delete()
    await c.message.answer(
        text="🆔 Digite o ID do courier (/id):",
        reply_markup=return_to_menu
    )
    await NewCourier.first()


async def courier_id(m: Message, repo: Repo, state: FSMContext):
    if m.text.isdigit():
        is_courier_exists = await repo.is_courier_exists(userid=m.text)
        if is_courier_exists:
            await m.answer(
                text="🚫 Este courier já está registrado.\n"
                     "Vá até o menu de gerenciamento de couriers para mais informações."
            )
            await state.finish()
            await manage_bot(m, repo)
            return
        await state.update_data(id=m.text)
        await m.answer(
            text="🧑‍💼 Digite o <b>nome completo do courier</b>:",
            reply_markup=return_to_menu
        )

        await NewCourier.next()
    else:
        await m.answer(text="🚫 <b>Digite um ID válido</b>")


async def courier_fio(m: Message, state: FSMContext):
    await state.update_data(name=m.text)
    await m.answer(text="📱 Digite o <b>número de telefone do courier</b> (começando com +7):")

    await NewCourier.next()


async def courier_number(m: Message, state: FSMContext):
    await state.update_data(number=m.text)
    await m.answer(text="💼 Envie a <b>página principal do passaporte do courier</b>:")
    await NewCourier.next()


async def courier_passport_main(m: Message, state: FSMContext):
    await state.update_data(passport_main=m.photo[0].file_id)
    await m.answer(
        text="💼 Agora envie a <b>página do passaporte com o registro de residência do courier</b>:"
    )
    await NewCourier.next()


async def courier_passport_registration(m: Message, state: FSMContext):
    await state.update_data(passport_registration=m.photo[0].file_id)
    await m.answer(
        text="💳 Ótimo, agora envie a <b>frente da carteira de motorista do courier</b>:"
    )
    await NewCourier.next()


async def courier_driving_license_front(m: Message, state: FSMContext):
    await state.update_data(driving_license_front=m.photo[0].file_id)
    await m.answer(
        text="💳 Agora envie o <b>verso da carteira de motorista do courier</b>:"
    )
    await NewCourier.next()


async def courier_driving_license_back(m: Message, state: FSMContext):
    await state.update_data(driving_license_back=m.photo[0].file_id)
    courier_data = await state.get_data()

    media = types.MediaGroup()
    media.attach_photo(courier_data['passport_main'])
    media.attach_photo(courier_data['passport_registration'])
    media.attach_photo(courier_data['driving_license_front'])
    media.attach_photo(courier_data['driving_license_back'])

    await m.answer_media_group(media=media, reply=True)
    await m.answer(
        text=f"""<b>Verifique os dados informados:</b>

🧑‍💼 Nome completo: <b>{courier_data['name']}</b>
📱 Número de telefone: <b>{courier_data['number']}</b>""",
        reply_markup=check_courier
    )
    await NewCourier.next()


async def courier_choice(m: Message, repo: Repo, state: FSMContext):
    if m.text == "👌 Tudo correto":
        courier_data = await state.get_data()
        partner_data = await repo.get_partner(userid=m.from_user.id)
        city = partner_data['city']
        courier = await repo.add_courier(
            userid=courier_data['id'],
            name=courier_data['name'],
            city=city,
            number=courier_data['number'],
            passport_main_id=courier_data['passport_main'],
            passport_registration_id=courier_data['passport_registration'],
            driver_license_front_id=courier_data['driving_license_front'],
            driver_license_back_id=courier_data['driving_license_back'],
            applied=True
        )
        await state.finish()
        try:
            await m.bot.send_message(
                chat_id=courier_data['id'],
                text=f"""
Olá, você foi designado como <b>courier da cidade {partner_data['city'].title()}!</b>
Use o comando /start para atualizar seus dados."""
            )
            await m.answer(
                text=f"""Você adicionou um courier!\nJá o notificamos sobre a nomeação.\n\n
{await generate_courier_data_message(courier[0], [])}""",
                reply_markup=ReplyKeyboardRemove()
            )
        except exceptions.ChatNotFound:
            await m.answer(
                text=f"""<b>Você adicionou o courier, mas não foi possível notificá-lo!</b>\n
Envie ao courier o <a href="https://t.me/dostavka30rus_bot">link do bot</a> e peça para ativá-lo.\n
{await generate_courier_data_message(courier[0], [])}""",
                reply_markup=ReplyKeyboardRemove()
            )
        await manage_bot(m, repo)

    elif m.text == "🔄 Preencher novamente":
        await state.finish()
        await m.answer(text="🆔 Digite o ID do gerente (/id):", reply_markup=return_to_menu)
        await NewCourier.first()

    elif m.text == "🏠 Voltar ao menu":
        await manage_bot(m, repo)


async def list_of_available_couriers(m: Message, repo: Repo):
    partner_data = await repo.get_partner(userid=m.chat.id)
    couriers_list = await repo.get_couriers_list(city=partner_data['city'])
    await m.answer(
        text="🚚 Couriers:",
        reply_markup=await get_pages_keyboard(key="couriers", array=couriers_list)
    )


async def show_chosen_page_couriers(c: CallbackQuery, callback_data: dict, repo: Repo):
    partner_data = await repo.get_partner(c.message.chat.id)
    couriers_list = await repo.get_couriers_list(city=partner_data['city'])
    current_page = int(callback_data.get("page"))

    try:
        await c.message.edit_reply_markup(
            await get_pages_keyboard(key="couriers", array=couriers_list, page=current_page)
        )
        await c.answer()
    except MessageNotModified:
        await c.answer(text="A página não foi alterada")


async def show_courier(c: CallbackQuery, callback_data: dict, repo: Repo):
    await c.answer()
    courier_userid = callback_data['courier_id']

    courier = await repo.get_courier(userid=courier_userid)
    courier_orders = await repo.get_couriers_orders(userid=courier['userid'])
    answer_message = await generate_courier_data_message(courier_data=courier, orders=courier_orders)

    await c.message.edit_text(
        text=answer_message,
        reply_markup=await courier_kb(courier_data=courier)
    )


async def courier_action(c: CallbackQuery, callback_data: dict, repo: Repo):
    action = callback_data['action']
    if action == "activate":
        await repo.set_courier_apply_status(userid=callback_data['courier_id'], applied=True)
        await c.answer(text="Courier ativado")
        courier_data = await repo.get_courier(userid=callback_data['courier_id'])
        courier_orders = await repo.get_couriers_orders(callback_data['courier_id'])
        await c.message.edit_text(
            text=await generate_courier_data_message(courier_data, orders=courier_orders),
            reply_markup=await courier_kb(courier_data)
        )

    elif action == "deactivate":
        await repo.set_courier_apply_status(userid=callback_data['courier_id'], applied=False)
        await c.answer(text="Courier desativado")
        courier_data = await repo.get_courier(userid=callback_data['courier_id'])
        courier_orders = await repo.get_couriers_orders(callback_data['courier_id'])
        await c.message.edit_text(
            text=await generate_courier_data_message(courier_data, orders=courier_orders),
            reply_markup=await courier_kb(courier_data)
        )

    elif action == "delete":
        courier_data = await repo.get_courier(userid=callback_data['courier_id'])
        courier_orders = await repo.get_couriers_orders(callback_data['courier_id'])
        await repo.delete_courier(userid=callback_data['courier_id'])
        await c.answer(text="Courier removido")
        try:
            await c.bot.send_message(
                chat_id=courier_data['userid'],
                text="<b>Seus privilégios de courier foram removidos.</b>\n\n"
                     "<i>Se tiver dúvidas, entre em contato com o suporte técnico.</i>"
            )
            await c.message.edit_text(f"""
<b>Courier nº {courier_data['id']} removido</b>

{await generate_courier_data_message(courier_data, courier_orders)}

O courier foi notificado sobre a remoção.
""")
        except exceptions.ChatNotFound:
            await c.message.edit_text(f"""
<b>Courier nº {courier_data['id']} removido</b>

{await generate_courier_data_message(courier_data, courier_orders)}

O courier não recebeu a notificação (<i>bot não ativado</i>)
""")

    elif action == "to_couriers":
        await c.answer()
        partner_data = await repo.get_partner(userid=c.message.chat.id)
        couriers_list = await repo.get_couriers_list(city=partner_data['city'])
        await c.message.edit_text(
            text="🚚 Couriers:",
            reply_markup=await get_pages_keyboard(key="couriers", array=couriers_list)
        )
