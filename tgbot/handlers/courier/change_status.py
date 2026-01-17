from aiogram.dispatcher import FSMContext
from aiogram.types import Message

from tgbot.handlers.courier.personal_profile import personal_profile
from tgbot.keyboards.default.courier.change_status import change_status_kb
from tgbot.services.repository import Repo
from tgbot.states.courier.change_status import ChangeStatus


async def ask_for_status(m: Message):
    await m.reply(text="Selecione um status na lista abaixo:",
                  reply_markup=change_status_kb)
    await ChangeStatus.first()


async def set_new_status(m: Message, repo: Repo, state: FSMContext):
    if m.text == "🛵 Livre":
        await repo.set_courier_status(userid=m.chat.id, status="Livre")
        await state.finish()
        await personal_profile(m=m, repo=repo)
    elif m.text == "🛵❗️ Ocupado":
        await repo.set_courier_status(userid=m.chat.id, status="Ocupado")
        await state.finish()
        await personal_profile(m=m, repo=repo)
    elif m.text == "📦 Em entrega":
        await repo.set_courier_status(userid=m.chat.id, status="Em entrega")
        await state.finish()
        await personal_profile(m=m, repo=repo)
    elif m.text == "✖️ Cancelar":
        await state.finish()
        await personal_profile(m=m, repo=repo)
