from aiogram.dispatcher import FSMContext
from aiogram.types import Message

from tgbot.keyboards.default.admin.main_menu import main_menu
from tgbot.services import Repo


async def start(m: Message, repo: Repo, state: FSMContext = None):
    if state is not None:
        await state.finish()

    admin_data = await repo.get_partner(userid=m.chat.id)
    if admin_data['ordersgroupid'] is None:
        await m.answer(
            text="⚠️ Você não configurou o grupo de pedidos."
                 "\nUse o comando /setting_groups para realizar a configuração."
        )
    if admin_data['couriersgroupid'] is None:
        await m.answer(
            text="⚠️ Você não configurou o grupo de solicitações de entregadores."
                 "\nUse o comando /setting_groups para realizar a configuração."
        )
    if admin_data['eventsgroupid'] is None:
        await m.answer(
            text="⚠️ Você não configurou o grupo de eventos."
                 "\nUse o comando /setting_groups para realizar a configuração."
        )

    await m.answer(
        text="Menu principal",
        reply_markup=main_menu
    )
