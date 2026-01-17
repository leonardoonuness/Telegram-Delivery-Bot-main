from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

check_courier = ReplyKeyboardMarkup(
    resize_keyboard=True,
    keyboard=[
        [
            KeyboardButton(
                text="👌 Tudo certo"
            ),
            KeyboardButton(
                text="🔄 Preencher novamente"
            )
        ],
        [
            KeyboardButton(
                text="🏠 Voltar ao menu"
            )
        ]
    ]
)
