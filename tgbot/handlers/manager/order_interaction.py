from aiogram.types import CallbackQuery
from aiogram.utils.exceptions import MessageNotModified

from tgbot.keyboards.inline.courier.order import courier_order_keyboard_kb
from tgbot.keyboards.inline.manager.choose_courier import get_couriers_keyboard
from tgbot.keyboards.inline.manager.order import order_keyboard
from tgbot.keyboards.inline.manager.order_status import change_order_status
from tgbot.services.repository import Repo


async def generate_order_data_message(order_data, courier_data=None, is_new: bool = True):
    order_message = ""
    customer_type = order_data['customertype']
    if is_new and customer_type == "Компания":
        order_message += f"🚩 Novo pedido nº{order_data['id']} | <b>Empresa</b>\n"
    elif is_new and customer_type == "Частное лицо":
        order_message += f"🚩 Novo pedido nº{order_data['id']} | <b>Pessoa Física</b>\n"
    elif is_new is False and customer_type == "Компания":
        order_message += f"🚩 Pedido nº{order_data['id']} | <b>Empresa</b>\n"
    else:
        order_message += f"🚩 Pedido nº{order_data['id']} | <b>Pessoa Física</b>\n"

    order_message += f"🏙️ Cidade: <code>{order_data['city'].title()}</code>\n"
    order_message += f"⏳ Status: <code>{order_data['status']}</code>\n"

    if courier_data is None:
        order_message += f"🚚 Entregador: <i>Não selecionado</i>\n"
    else:
        order_message += f"🚚 Entregador: nº{courier_data['id']} | <i>{courier_data['name']}</i>\n"

    order_message += f"""
📤 Remetente:
Nome: <code>{order_data['customername']}</code>
Endereço: <code>{order_data['customeraddress']}</code>
Telefone: {order_data['customernumber']}

📥 Destinatário:
Nome completo: <code>{order_data['ordername']}</code>
Endereço: <code>{order_data['orderaddress']}</code>
Telefone: {order_data['ordernumber']}

📦 Sobre o pedido:
Data e horário da entrega: <code>{order_data['ordertime']}</code>
Comentário do pedido: <code>{order_data['otherdetails']}</code>"""
    return order_message


# alterar status do pedido
async def change_order_status_kb(call: CallbackQuery, callback_data: dict):
    await call.answer(text="Selecione o status na lista abaixo do pedido")
    order_id = callback_data.get("order_id")
    await call.message.edit_reply_markup(reply_markup=await change_order_status(order_id=order_id))


async def change_order_status_db(call: CallbackQuery, callback_data: dict, repo: Repo):
    order_id = int(callback_data.get("order_id"))
    order_status = callback_data.get("status")
    couriers_list = [courier['userid'] for courier in await repo.get_couriers_list()]
    if order_status == "Вернуться":
        order_data = await repo.get_order(order_id=order_id)
        courier_id = order_data['courierid']
        if call.message.chat.id not in couriers_list:
            await call.message.edit_text(
                text=await generate_order_data_message(
                    order_data=order_data,
                    courier_data=await repo.get_courier(courier_id) if courier_id is not None else None,
                    is_new=False
                ),
                reply_markup=await order_keyboard(order_id=order_id)
            )
        else:
            await call.message.edit_text(
                text=await generate_order_data_message(
                    order_data=order_data,
                    courier_data=await repo.get_courier(courier_id) if courier_id is not None else None,
                    is_new=False
                ),
                reply_markup=await courier_order_keyboard_kb(order_id=order_id)
            )

    else:
        await repo.change_order_status(order_id=order_id, order_status=order_status)
        order_data = await repo.get_order(order_id=order_id)
        print(order_data['city'])
        courier_id = order_data['courierid']
        if call.message.chat.id not in couriers_list:
            await call.message.edit_text(
                text=await generate_order_data_message(
                    order_data=order_data,
                    courier_data=await repo.get_courier(courier_id) if courier_id is not None else None,
                    is_new=False
                ),
                reply_markup=await order_keyboard(order_id=order_id)
            )
        else:
            await call.message.edit_text(
                text=await generate_order_data_message(
                    order_data=order_data,
                    courier_data=await repo.get_courier(courier_id) if courier_id is not None else None,
                    is_new=False
                ),
                reply_markup=await courier_order_keyboard_kb(order_id=order_id)
            )
        await call.bot.send_message(
            chat_id=order_data['customerid'],
            text=f"🚩 Status do pedido nº{order_id} atualizado!\n"
                 f"⏳ Status: <i>{order_data['status']}</i>"
        )
        city_data = await repo.get_partner(city=order_data['city'])
        await call.bot.send_message(
            chat_id=city_data['ordersgroupid'],
            text=f"🚩 Status do pedido nº{order_id} atualizado!\n"
                 f"⏳ Status: <i>{order_data['status']}</i>"
        )
        if order_data['courierid'] is not None and call.message.chat.id not in couriers_list:
            await call.bot.send_message(
                chat_id=order_data['courierid'],
                text=f"🚩 Status do pedido nº{order_id} atualizado!\n"
                     f"⏳ Status: <i>{order_data['status']}</i>"
            )
        await call.answer(f"Status do pedido nº{order_id} alterado para {order_status}")


# alterar entregador do pedido
async def list_of_available_couriers(call: CallbackQuery, callback_data: dict, repo: Repo):
    await call.answer(text="Selecione um entregador na lista suspensa")
    order_id = callback_data['order_id']
    order = await repo.get_order(order_id=order_id)
    available_couriers = await repo.get_available_couriers_list(city=order['city'])
    await call.message.edit_reply_markup(
        reply_markup=await get_couriers_keyboard(array=available_couriers, order_id=callback_data['order_id'])
    )
    await call.answer()


async def set_order_courier(call: CallbackQuery, callback_data: dict, repo: Repo):
    order_id = callback_data['order_id']
    order_data = await repo.get_order(order_id=order_id)
    courier_id = order_data['courierid']

    couriers_list = [courier['userid'] for courier in await repo.get_couriers_list()]
    if callback_data['courier_id'] == "Вернуться":
        if call.message.chat.id not in couriers_list:
            await call.message.edit_text(
                text=await generate_order_data_message(
                    order_data=order_data,
                    courier_data=await repo.get_courier(courier_id) if courier_id is not None else None,
                    is_new=False
                ),
                reply_markup=await order_keyboard(order_id=order_id)
            )
        else:
            await call.message.edit_text(
                text=await generate_order_data_message(
                    order_data=order_data,
                    courier_data=await repo.get_courier(courier_id) if courier_id is not None else None,
                    is_new=False
                ),
                reply_markup=await courier_order_keyboard_kb(order_id=order_id)
            )

    else:
        choosed_courier_id = callback_data['courier_id']
        courier_data = await repo.get_courier(userid=choosed_courier_id)
        await repo.change_order_courier(order_id=order_id, courier_userid=choosed_courier_id)
        if call.message.chat.id not in couriers_list:
            await call.message.edit_text(
                text=await generate_order_data_message(
                    order_data=order_data,
                    courier_data=await repo.get_courier(courier_id) if courier_id is not None else None,
                    is_new=False
                ),
                reply_markup=await order_keyboard(order_id=order_id)
            )
        else:
            await call.message.edit_text(
                text=await generate_order_data_message(
                    order_data=order_data,
                    courier_data=await repo.get_courier(courier_id) if courier_id is not None else None,
                    is_new=False
                ),
                reply_markup=await courier_order_keyboard_kb(order_id=order_id)
            )

        await call.bot.send_message(
            chat_id=choosed_courier_id,
            text=await generate_order_data_message(
                order_data=order_data,
                courier_data=await repo.get_courier(courier_id) if courier_id is not None else None,
                is_new=False
            ),
            reply_markup=await courier_order_keyboard_kb(order_id=order_id)
        )
        await call.message.answer(
            text=f"🚩 Entregador do pedido nº{order_id} alterado!\n"
                 f"🚚 Entregador: nº{courier_data['id']} {courier_data['name']}"
        )
        await call.answer(
            text=f"O pedido foi atribuído ao entregador {courier_data['name']}",
            show_alert=True
        )
    await call.answer()


async def current_page_error(call: CallbackQuery):
    await call.answer(cache_time=60)


# atualizar pedido
async def update_order_info(call: CallbackQuery, callback_data: dict, repo: Repo):
    order_id = callback_data['order_id']
    order_data = await repo.get_order(order_id=order_id)
    courier_id = order_data['courierid']
    try:
        couriers_list = [courier['userid'] for courier in await repo.get_couriers_list()]
        if call.message.chat.id not in couriers_list:
            await call.message.edit_text(
                text=await generate_order_data_message(
                    order_data=order_data,
                    courier_data=await repo.get_courier(courier_id) if courier_id is not None else None,
                    is_new=False
                ),
                reply_markup=await order_keyboard(order_id=order_id)
            )
        else:
            await call.message.edit_text(
                text=await generate_order_data_message(
                    order_data=order_data,
                    courier_data=await repo.get_courier(courier_id) if courier_id is not None else None,
                    is_new=False
                ),
                reply_markup=await courier_order_keyboard_kb(order_id=order_id)
            )

        await call.answer(text=f"Pedido nº{order_id} atualizado.")
    except MessageNotModified:
        await call.answer(text=f"Nenhuma alteração no pedido nº{order_id}.")
