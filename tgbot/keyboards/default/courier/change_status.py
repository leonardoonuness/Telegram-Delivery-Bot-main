from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

change_status_kb = ReplyKeyboardMarkup(
    resize_keyboard=True,
    keyboard=[
        [
            KeyboardButton(
                text="🛵 Livre"
            ),
            KeyboardButton(
                text="🛵❗️ Ocupado"
            )
        ],
        [
            KeyboardButton(
                text="📦 Em entrega"
            )
        ],
        [
            KeyboardButton(
                text="✖️ Cancelar"
            ),
            KeyboardButton(
                text="🏠 Voltar ao menu"
            )
        ]
    ]
)
