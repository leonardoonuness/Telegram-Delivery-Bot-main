from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(
                text="🧑‍💼 Área do usuário"
            )
        ],
        [
            KeyboardButton(
                text="🙋 Suporte técnico"
            )
        ]
    ],
    resize_keyboard=True
)
