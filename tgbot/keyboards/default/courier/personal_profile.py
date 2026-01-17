from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

personal_profile_kb = ReplyKeyboardMarkup(
    resize_keyboard=True,
    keyboard=[
        [
            KeyboardButton(
                text="📦 Meus pedidos"
            ),
            KeyboardButton(
                text="⏳ Alterar status"
            )
        ],
        [
            KeyboardButton(
                text="🔨 Excluir perfil"
            )
        ],
        [
            KeyboardButton(
                text="🏠 Ver voltar ao menu"
            )
        ]
    ]
)
