from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from tgbot.keyboards.inline.manager.callback_data import new_courier


async def courier_request_kb(courier_id: int):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="👌 Aprovar solicitação",
                    callback_data=new_courier.new(courier_id=courier_id, status=True)
                )
            ],
            [
                InlineKeyboardButton(
                    text="✖️ Rejeitar solicitação",
                    callback_data=new_courier.new(courier_id=courier_id, status=False)
                )
            ]
        ]
    )
    return keyboard
