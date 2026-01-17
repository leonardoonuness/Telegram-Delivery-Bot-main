from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

delete_profile_kb = ReplyKeyboardMarkup(
    resize_keyboard=True,
    keyboard=[
        [
            KeyboardButton(
                text="✅ Sim, tenho certeza"
            ),
            KeyboardButton(
                text="✖️ Não, mudei de ideia"
            )
        ],
        [
            KeyboardButton(
                text="🏠 Voltar ao menu"
            )
        ]
    ]
)
