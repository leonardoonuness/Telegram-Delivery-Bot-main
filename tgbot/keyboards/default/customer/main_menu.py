from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


async def main_menu(reg: bool):
    if reg:
        keyboard = ReplyKeyboardMarkup(
            row_width=1,
            resize_keyboard=True,
            keyboard=[
                [
                    KeyboardButton(
                        text="🚩 Criar pedido"
                    ),
                    KeyboardButton(
                        text="👨‍💻 Área pessoal"
                    )
                ],
                [
                    KeyboardButton(
                        text="🗺️ Mapa de preços de entrega"  # url="https://goo.su/3yKr"
                    )
                ],
                [
                    KeyboardButton(
                        text="🚀 Nossos serviços"
                    ),
                    KeyboardButton(
                        text="🙋 Suporte técnico"
                    )
                ]
            ]
        )
    else:
        keyboard = ReplyKeyboardMarkup(
            row_width=1,
            resize_keyboard=True,
            keyboard=[
                [
                    KeyboardButton(
                        text="✍️ Cadastrar-se"
                    )
                ],
                [
                    KeyboardButton(
                        text="🗺️ Mapa de preços de entrega"  # url="https://goo.su/3yKr"
                    )
                ],
                [
                    KeyboardButton(
                        text="🚀 Nossos serviços"
                    ),
                    KeyboardButton(
                        text="🙋 Suporte técnico"
                    )
                ]
            ]
        )
    return keyboard
