from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

manage_couriers = ReplyKeyboardMarkup(
    resize_keyboard=True,
    keyboard=[
        [
            KeyboardButton(
                text="📋 Lista de entregadores"
            )
        ],
        [
            KeyboardButton(
                text="🏠 Voltar ao menu"
            )
        ]
    ]
)
