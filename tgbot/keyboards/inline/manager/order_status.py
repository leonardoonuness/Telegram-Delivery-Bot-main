from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from tgbot.keyboards.inline.manager.callback_data import order_status


async def change_order_status(order_id: int):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Pedido aceito",
                    callback_data=order_status.new(order_id=order_id,
                                                   status="Pedido aceito")
                ),
            ],
            [
                InlineKeyboardButton(
                    text="📤 O entregador retirou o pedido",
                    callback_data=order_status.new(order_id=order_id,
                                                   status="O entregador retirou o pedido")
                )
            ],
            [
                InlineKeyboardButton(
                    text="📥 O entregador entregou o pedido",
                    callback_data=order_status.new(order_id=order_id,
                                                   status="O entregador entregou o pedido")
                )
            ],
            [
                InlineKeyboardButton(
                    text="✖️ Cancelar pedido",
                    callback_data=order_status.new(order_id=order_id,
                                                   status="Cancelar pedido")
                ),
                InlineKeyboardButton(
                    text="🏠 Voltar",
                    callback_data=order_status.new(order_id=order_id,
                                                   status="Voltar")
                )
            ],
        ]
    )
    return keyboard
