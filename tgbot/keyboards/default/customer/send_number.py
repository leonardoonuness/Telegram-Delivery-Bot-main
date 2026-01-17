from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

ask_phone_number = ReplyKeyboardMarkup(
    resize_keyboard=True,
    keyboard=[
        [
            KeyboardButton(
                text="📱 Enviar telefone",
                request_contact=True
            )
        ],
        [
            KeyboardButton(
                text="🏠 Voltar ao menu"
            )
        ]
    ]
)
