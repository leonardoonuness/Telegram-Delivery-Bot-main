from aiogram.dispatcher import FSMContext
from aiogram.types import Message, ReplyKeyboardRemove

from tgbot.handlers.courier.personal_profile import personal_profile
from tgbot.keyboards.default.courier.delete_profile import delete_profile_kb
from tgbot.services.event_handlers import courier_delete_profile
from tgbot.services.repository import Repo
from tgbot.states.courier.delete_profile import DeleteAccount


async def delete_profile(m: Message):
    await m.reply(
        "‼️ Tem certeza de que deseja excluir seu perfil?\n"
        "Os pedidos que você concluiu ficarão disponíveis caso você se registre novamente.",
        reply_markup=delete_profile_kb
    )
    await DeleteAccount.first()


async def delete_profile_yes(m: Message, state: FSMContext, repo: Repo):
    courier_data = await repo.get_courier(userid=m.chat.id)
    await courier_delete_profile(m=m, courier_data=courier_data)
    await repo.delete_courier(userid=m.chat.id)
    await m.reply(
        text="🔨 <b>Sua conta foi excluída!</b>\n"
             "Para se registrar novamente, use o comando /start",
        reply_markup=ReplyKeyboardRemove(),
        parse_mode="html"
    )
    await state.finish()


async def delete_profile_no(m: Message, state: FSMContext, repo: Repo):
    await state.finish()
    await personal_profile(m=m, repo=repo)
