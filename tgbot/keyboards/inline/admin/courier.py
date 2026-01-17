from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from tgbot.keyboards.inline.admin.callback_data import courier


async def courier_kb(courier_data):
    markup = InlineKeyboardMarkup()
    if courier_data['applied'] is False:
        markup.add(InlineKeyboardButton(
            text="✅ Ativar",
            callback_data=courier.new(
                courier_id=courier_data['userid'],
                action="activate"
            )
        ))
    else:
        markup.add(InlineKeyboardButton(
            text="❌ Desativar",
            callback_data=courier.new(
                courier_id=courier_data['userid'],
                action="deactivate"
            )
        ))
    markup.add(InlineKeyboardButton(
        text="🗑️ Excluir parceiro",
        callback_data=courier.new(
            courier_id=courier_data['userid'],
            action="delete"
        )
    ))
    markup.add(InlineKeyboardButton(
        text="🤝 Voltar à lista de entregadores",
        callback_data=courier.new(
            courier_id="to_couriers",
            action="to_couriers"
        )
    ))
    return markup
