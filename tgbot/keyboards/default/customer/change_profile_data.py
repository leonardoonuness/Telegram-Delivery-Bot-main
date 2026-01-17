from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


async def change_profile_data(user_type: str):
    if user_type == "Empresa":
        keyboard = ReplyKeyboardMarkup(
            resize_keyboard=True,
            keyboard=[
                [
                    KeyboardButton(
                        text="👥 Nome da empresa"
                    )
                ],
                [
                    KeyboardButton(
                        text="📬 Endereço"
                    ),
                    KeyboardButton(
                        text="📱 Número"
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
    else:
        keyboard = ReplyKeyboardMarkup(
            resize_keyboard=True,
            keyboard=[
                [
                    KeyboardButton(
                        text="🧑‍💼 Nome completo"
                    )
                ],
                [
                    KeyboardButton(
                        text="📬 Endereço"
                    ),
                    KeyboardButton(
                        text="📱 Número"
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
    return keyboard
