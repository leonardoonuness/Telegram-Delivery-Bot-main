from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from tgbot.keyboards.inline.manager.callback_data import order


async def order_keyboard(order_id: int):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="⏳ Alterar status",
                    callback_data=order.new(item="change_status",
                                            order_id=order_id)
                )
            ],
            [
                InlineKeyboardButton(
                    text="📦 Escolher entregador",
                    callback_data=order.new(item="choose_courier",
                                            order_id=order_id)
                )
            ],
            [
                InlineKeyboardButton(
                    text="🔄 Atualizar",
                    callback_data=order.new(item="update_info",
                                            order_id=order_id)
                )
            ]
        ]
    )
    return keyboard
