from aiogram.types import Message

from tgbot.keyboards.default.customer.personal_profile import personal_profile_kb
from tgbot.services.repository import Repo


async def personal_profile(m: Message, repo: Repo):
    user_data = await repo.get_customer(userid=m.chat.id)
    user_orders = await repo.get_customer_orders(userid=m.chat.id)
    orders_number = len(user_orders)

    answer_message = f"""<b>Informações da conta nº{user_data['id']}</b>

🧑‍💼 <b>Informações gerais</b>:
Tipo de conta: <code>{user_data['usertype']}</code>
Nome: <code>{user_data['name']}</code>
Cidade: <code>{user_data['city'].title()}</code>
Endereço: <code>{user_data['address']}</code>
Número: {user_data['number']}

📦 <b>Pedidos</b>:
Total de pedidos: {orders_number}"""

    await m.reply(text=answer_message,
                  reply_markup=personal_profile_kb)
