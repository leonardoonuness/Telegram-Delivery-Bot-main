from aiogram.types import CallbackQuery

from tgbot.services.repository import Repo


async def change_courier_apply_status(call: CallbackQuery, callback_data: dict, repo: Repo):
    await call.answer(
        text=f"Você {'aceitou' if callback_data.get('status') == 'True' else 'rejeitou'}"
             f" a solicitação nº{callback_data.get('courier_id')}"
    )
    courier_id = callback_data.get("courier_id")

    status = True if callback_data.get("status") == 'True' else False

    await repo.set_courier_apply_status(userid=courier_id, applied=status)
    courier_data = await repo.get_courier(userid=courier_id)

    if status:
        await repo.set_courier_status(userid=courier_id, status='Livre')
        await call.message.edit_text(text=f"""🚚 Entregador nº{courier_data['id']} registrado

👨 Dados:
Nome: <code>{courier_data['name']}</code>
Número: {courier_data['number']}

⏳ Status da solicitação:
✅ Aprovada""")
        await call.bot.send_message(chat_id=courier_data['userid'],
                                    text=f"""✅ <b>Sua inscrição foi aprovada</b>
Agora você receberá pedidos dos gerentes.""")
    else:
        await call.message.edit_text(text=f"""🚚 Entregador nº{courier_data['id']} registrado

👨 Dados:
Nome: <code>{courier_data['name']}</code>
Número: {courier_data['number']}

⏳ Status da solicitação:
✖ Rejeitada""")
        await call.bot.send_message(chat_id=courier_data['userid'],
                                    text=f"""✖ <b>Sua inscrição nº{courier_data['id']} foi rejeitada</b>
Se você acha que houve um erro, entre em contato com o suporte técnico.""")
