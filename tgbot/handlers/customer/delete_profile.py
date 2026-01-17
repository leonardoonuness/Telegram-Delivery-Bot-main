from aiogram.dispatcher import FSMContext
from aiogram.types import Message, ReplyKeyboardRemove

from tgbot.handlers.customer.personal_profile import personal_profile
from tgbot.keyboards.default.customer.delete_profile import delete_profile_kb
from tgbot.services.repository import Repo
from tgbot.states.customer.delete_profile import DeleteAccount


async def delete_profile(m: Message):
    await m.reply(
        "‼️ Você tem certeza de que deseja excluir seu perfil?\n"
        "Os pedidos que você realizou estarão disponíveis em uma nova inscrição.",
        reply_markup=delete_profile_kb
    )
    await DeleteAccount.first()


async def delete_profile_yes(m: Message, state: FSMContext, repo: Repo):
    customer_data = await repo.get_customer(userid=m.chat.id)
    # await customer_delete_profile(m=m, customer_data=customer_data)
    await repo.delete_customer(userid=m.chat.id)
    await m.reply(
        text="🔨 <b>Seu perfil foi excluído!</b>\n"
             "Para se registrar novamente, use o comando /start",
        reply_markup=ReplyKeyboardRemove()
    )
    await state.finish()


async def delete_profile_no(m: Message, state: FSMContext, repo: Repo):
    await state.finish()
    await personal_profile(m=m, repo=repo)
