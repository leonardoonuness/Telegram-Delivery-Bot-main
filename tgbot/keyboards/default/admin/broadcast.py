from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

broadcast = ReplyKeyboardMarkup(
    resize_keyboard=True,
    keyboard=[
        [
            KeyboardButton(
                text="✉️ Enviar"
            ),
            KeyboardButton(
                text="🔀 Outro post"
            )
        ],
        [
            KeyboardButton(text="🏠 Voltar ao menu")
        ]
    ]
)
