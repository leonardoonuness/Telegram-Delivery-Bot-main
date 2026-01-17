from aiogram.types import Message

from tgbot.keyboards.default.courier.personal_profile import personal_profile_kb
from tgbot.services.repository import Repo


async def personal_profile(m: Message, repo: Repo):
    user_data = await repo.get_courier(userid=m.chat.id)
    user_orders = await repo.get_couriers_orders(userid=m.chat.id)
    orders_number = len(user_orders)

    answer_message = f"""<b>Informações da conta nº {user_data['id']}</b>

🧑‍💼 <b>Informações gerais</b>:
Tipo de conta: <code>Entregador</code>
Status: <code>{user_data['status']}</code>
Nome: <code>{user_data['name']}</code>
Cidade: <code>{user_data['city'].title()}</code>
Telefone: {user_data['number']}

📦 <b>Pedidos</b>:
Quantidade total de pedidos concluídos: {orders_number}"""

    await m.reply(
        text=answer_message,
        reply_markup=personal_profile_kb
    )
