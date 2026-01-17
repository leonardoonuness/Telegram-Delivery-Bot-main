from aiogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup

from tgbot.services.repository import Repo


async def get_customer(m: Message, repo: Repo):
    args = m.get_args()
    if len(args) > 0:
        try:
            requestor_data = await repo.get_manager(userid=m.chat.id)  # @TODO entender a parte do requisitante
            customer_data = await repo.get_customer(serial_id=int(args))
            if requestor_data['city'] != customer_data['city']:
                await m.answer(
                    text="Você não pode visualizar informações de clientes de outras cidades."
                )
                return
            answer_message = f"""<b>🔎 Informações do cliente nº {customer_data["id"]}</b>

Nome completo: {customer_data['name']}
Número de telefone: {customer_data['number']}

📦 Pedidos realizados: {len(await repo.get_couriers_orders(userid=int(args)))}"""
            await m.reply(
                text=answer_message,
                reply_markup=InlineKeyboardMarkup(
                    inline_keyboard=[[
                        InlineKeyboardButton(
                            text="Escrever para o cliente",
                            url=f"tg://user?id={customer_data['userid']}"
                        )
                    ]]
                )
            )
        except TypeError:
            await m.reply("<b>🔎 Não existe cliente com esse número.</b>")
    else:
        answer_message = """Digite o comando no seguinte formato:
<code>/cliente 41</code>
onde 41 é o número do cliente."""
        await m.reply(text=answer_message)
