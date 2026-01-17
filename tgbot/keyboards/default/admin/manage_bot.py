from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


async def manage_bot_kb(is_main: bool, is_activated: bool):
    if is_main:
        keyboard = ReplyKeyboardMarkup(
            resize_keyboard=True,
            keyboard=[
                [
                    KeyboardButton(
                        text="📢 Transmissão"
                    )
                ],
                [
                    KeyboardButton(text="🤝 Parceiros"),
                    KeyboardButton(text="👨‍💼 Gerentes"),
                    KeyboardButton(text="🚚 Entregadores")
                ],
                [
                    KeyboardButton(text="❌ Desativar bot") if is_activated else KeyboardButton(
                        text="✅ Ativar bot")
                ],
                [
                    KeyboardButton(
                        text="⚙️ Status do servidor"
                    )
                ],
                [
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
                        text="📢 Transmissão"
                    )
                ],
                [
                    KeyboardButton(text="👨‍💼 Gerentes"),
                    KeyboardButton(text="🚚 Entregadores")
                ],
                [
                    KeyboardButton(
                        text="⚙️ Status do servidor"
                    )
                ],
                [
                    KeyboardButton(
                        text="🏠 Voltar ao menu"
                    )
                ]
            ]
        )
    return keyboard
