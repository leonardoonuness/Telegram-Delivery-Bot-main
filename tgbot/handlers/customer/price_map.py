from aiogram.types import Message

from tgbot.keyboards.default.customer.return_to_menu import return_to_menu


async def price_map(m: Message):
    await m.answer(
        text="🗺️ Mapa de preços para entrega:\n"
             "https://yandex.com/maps/?um=constructor%3Af7321616e10ccd5619d9624f0e870e3343a1aa6e28f87d0298369bb7d1cd4cc5&source=constructorLink",
        reply_markup=return_to_menu
    )
