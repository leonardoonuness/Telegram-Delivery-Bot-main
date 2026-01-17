from aiogram.types import Message

from tgbot.services.repository import Repo


async def get_courier(m: Message, repo: Repo):
    args = m.get_args()
    if len(args) > 0:
        try:
            # requestor_data = await repo.get  # @TODO entender a parte do requisitante
            courier_data = await repo.get_courier(serial_id=int(args))
            answer_message = f"""<b>🔎 Informações do courier nº {courier_data["id"]}</b>

Status: {courier_data['status']}
Nome completo: {courier_data['name']}
Número de telefone: {courier_data['number']}

📦 Pedidos assumidos: {len(await repo.get_couriers_orders(userid=int(args)))}"""
            await m.reply(text=answer_message)
        except TypeError:
            await m.reply("<b>🔎 Não existe courier com esse número.</b>")
    else:
        answer_message = """Digite o comando no seguinte formato:
<code>/courier 41</code>
onde 41 é o número do courier."""
        await m.reply(text=answer_message)
