from aiogram.dispatcher import FSMContext
from aiogram.types import Message, ReplyKeyboardRemove, CallbackQuery
from aiogram.utils.exceptions import ChatNotFound

from tgbot.handlers.manager.order_interaction import generate_order_data_message
from tgbot.keyboards.default.customer.check_order import check_order
from tgbot.keyboards.default.customer.choose_time import choose_time
from tgbot.keyboards.default.customer.main_menu import main_menu
from tgbot.keyboards.default.customer.return_to_menu import return_to_menu
from tgbot.keyboards.inline.customer.aiogramcalendar import create_calendar, process_calendar_selection
from tgbot.keyboards.inline.manager.order import order_keyboard
from tgbot.services.repository import Repo
from tgbot.states.customer.order import Order


async def order_starts(m: Message, repo: Repo):
    is_customer_exists = await repo.is_customer_exists(user_id=m.chat.id)

    if is_customer_exists:
        customer = await repo.get_customer(userid=m.chat.id)
        partner = await repo.get_partner(city=customer['city'])
        if not partner['working']:
            await m.answer(text="<b>No momento não estamos aceitando pedidos. Pedimos desculpas pelo inconveniente!</b>")
            return
        customer_data = await repo.get_customer(userid=m.chat.id)
        if customer_data['usertype'] == "Pessoa física":
            answer_message = "Digite os dados do <b>destinatário</b> no seguinte formato:" \
                             "\nNome completo" \
                             "\nNúmero de telefone" \
                             "\nEndereço do destinatário"
        else:
            answer_message = "Digite os dados do <b>destinatário</b> no seguinte formato:" \
                             "\nNome completo" \
                             "\nNúmero de telefone" \
                             "\nEndereço do destinatário" \
                             "\nData e hora da entrega"
        await m.reply(text=answer_message,
                      reply_markup=return_to_menu)
        await Order.first()


async def order_all_info(m: Message, repo: Repo, state: FSMContext):
    customer_data = await repo.get_customer(userid=m.chat.id)
    user_type = customer_data['usertype']
    await state.update_data(user_type=user_type)

    spliced_info = m.text.splitlines()
    if user_type == "Pessoa física":
        if len(spliced_info) == 3:
            order_name, order_number, order_address = spliced_info
            await state.update_data(
                order_name=order_name,
                order_number=order_number,
                order_address=order_address,
            )
            await m.answer(
                text=f"⏰ Escolha a data de entrega:",
                reply_markup=create_calendar(),
            )
            await Order.order_date.set()
        else:
            await m.answer(text="✖️ Digite o texto no formato indicado.")
    else:
        if len(spliced_info) == 4:
            order_name, order_number, order_address, order_datetime = spliced_info
            await state.update_data(
                order_name=order_name,
                order_number=order_number,
                order_address=order_address,
                order_datetime=order_datetime,
            )
            await m.answer(
                text=f"""Escreva uma descrição detalhada do que precisa ser comprado ou retirado pelo entregador

<i>Por exemplo:
- Comprar leite no supermercado conforme sua lista
- Em qualquer outra loja podemos comprar o item solicitado</i>""",
                reply_markup=return_to_menu,
            )
            await Order.other_details.set()
        else:
            await m.answer(text="✖️ Digite o texto no formato indicado.")


async def order_date(call: CallbackQuery, callback_data: dict, state: FSMContext):
    selected, date = await process_calendar_selection(call, callback_data)
    if selected:
        await call.message.edit_text(text=f"Data selecionada: {date.strftime('%d.%m.%Y')}")
        await state.update_data(order_date=date.strftime("%d.%m.%Y"))

        await call.message.answer(text="⏰ Escolha o horário de entrega:",
                                  reply_markup=choose_time)

        await Order.order_time.set()


async def order_time(m: Message, state: FSMContext):
    await state.update_data(order_time=m.text)

    await m.answer(
        text=f"""Escreva uma descrição detalhada do que precisa ser comprado ou retirado pelo entregador

<i>Por exemplo:
- Comprar leite no supermercado conforme sua lista
- Em qualquer outra loja podemos comprar o item solicitado</i>""",
        reply_markup=return_to_menu)

    await Order.other_details.set()


async def order_other_details(m: Message, repo: Repo, state: FSMContext):
    other_details = m.text
    async with state.proxy() as data:
        data['other_details'] = other_details
        order_data = data
    customer_data = await repo.get_customer(userid=m.chat.id)
    if 'order_datetime' not in data:
        order_datetime = f"{data['order_time']} {data['order_date']}"
    else:
        order_datetime = data['order_datetime']

    await m.reply(text=f"""🚩 Seu pedido
⏳ Status: <i>Em edição</i>    
🚚 Entregador: <i>Não selecionado</i>

📤 Remetente:
Nome: <code>{customer_data['name']}</code>
Endereço: <code>{customer_data['address']}</code>
Telefone: {customer_data['number']}</code>

📥 Destinatário:
Nome: <code>{order_data['order_name']}</code>
Endereço: <code>{order_data['order_address']}</code>
Telefone: {order_data['order_number']}</code>

📦 Sobre o pedido:
Data e hora da entrega: <code>{order_datetime}</code>
Comentário: <code>{order_data['other_details']}</code>
""",
                  reply_markup=check_order)
    await Order.next()


async def order_user_choice(m: Message, repo: Repo, state=FSMContext):
    if m.text == "👌 Está correto":
        order_data = await state.get_data()
        customer_data = await repo.get_customer(userid=m.chat.id)
        if 'order_datetime' not in order_data:
            order_datetime = f"{order_data['order_time']} {order_data['order_date']}"
        else:
            order_datetime = order_data['order_datetime']

        order_id = await repo.add_order(city=customer_data['city'], customer_userid=m.chat.id,
                                        customer_type=customer_data["usertype"], customer_name=customer_data["name"],
                                        customer_address=customer_data["address"],
                                        customer_number=customer_data["number"], order_name=order_data["order_name"],
                                        order_address=order_data["order_address"],
                                        order_number=order_data["order_number"], order_time=order_datetime,
                                        other_details=order_data["other_details"])

        order_data = await repo.get_order(order_id=order_id)
        city_info = await repo.get_partner(city=customer_data['city'])
        if city_info['ordersgroupid'] is None:
            await m.answer("Ocorreu um erro, já notificamos o administrador.")
            await m.bot.send_message(chat_id=city_info['userid'], text=f"")
            await state.finish()
            await m.answer(text="Menu principal",
                           reply_markup=await main_menu(reg=True))
            return
        try:
            await m.bot.send_message(chat_id=city_info['ordersgroupid'],
                                     text=await generate_order_data_message(order_data=order_data,
                                                                            is_new=True),
                                     reply_markup=await order_keyboard(order_id=order_id))
        except ChatNotFound:
            print(f"Chat {city_info['ordersgroupid']} não encontrado. Provavelmente o bot não foi adicionado a este grupo.")

        await m.answer(
            text=f"🚩 Pedido nº{order_id} enviado!\n"
                 f"⏳ Status: <i>Em processamento</i>",
            reply_markup=ReplyKeyboardRemove()
        )
        await state.finish()
        await m.answer(text="Menu principal",
                       reply_markup=await main_menu(reg=True))
    elif m.text == "🔄 Preencher novamente":
        await state.reset_data()
        customer = await repo.get_customer(userid=m.chat.id)
        customer_type = customer['usertype']

        if customer_type == "Pessoa física":
            answer_message = "Digite os dados do <b>destinatário</b> no seguinte formato:\nNome completo\nNúmero de telefone\nEndereço"
        else:
            answer_message = "Digite os dados do <b>destinatário</b> no seguinte formato:\nNome completo\nNúmero de telefone\nEndereço\nData e hora da entrega"
        await m.answer(
            text=answer_message,
            reply_markup=return_to_menu,
        )
        await Order.first()
