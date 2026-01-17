from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

check_partner = ReplyKeyboardMarkup(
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
