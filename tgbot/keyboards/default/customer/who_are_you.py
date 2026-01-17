from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

who_are_you = ReplyKeyboardMarkup(
    resize_keyboard=True,
    keyboard=[
        [
            KeyboardButton(
                text="👥 Empresa"
            ),
            KeyboardButton(
                text="👨‍💻 Pessoa física"
            )
        ],
        [
            KeyboardButton(
                text="🚚 Tornar-se entregador"
            )
        ],
        [
            KeyboardButton(
                text="🏠 Voltar ao menu"
            )
        ]
    ]
)
