from aiogram.types import Message

from tgbot.keyboards.default.customer.return_to_menu import return_to_menu


async def tech_support(m: Message):
    await m.reply(text="""<b>Suporte Técnico CHEGOJA</b>
Email: zamixzx@gmail.com
Telegram: @leonardoonunes
WhatsApp: +5586999082546 (<a href='https://wa.me/5586999082546'>Acessar</a>)
Telefone: mesmo""",
                  reply_markup=return_to_menu,
                  disable_web_page_preview=True)
