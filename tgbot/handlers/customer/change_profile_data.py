from aiogram.dispatcher import FSMContext
from aiogram.types import Message

from tgbot.handlers.customer.personal_profile import personal_profile
from tgbot.keyboards.default.customer.change_profile_data import change_profile_data
from tgbot.keyboards.default.customer.return_to_menu import return_to_menu
from tgbot.services.event_handlers import customer_changed_profile_data
from tgbot.services.repository import Repo
from tgbot.states.customer.change_info import ChangeInfo


async def change_user_data(m: Message, repo: Repo):
    user = await repo.get_customer(userid=m.chat.id)
    await m.reply(
        text="🖊️ Escolha qual informação você deseja alterar:",
        reply_markup=await change_profile_data(user_type=user['usertype'])
    )
    await ChangeInfo.first()


async def user_choice(m: Message, repo: Repo, state: FSMContext):
    if m.text == "👥 Nome da empresa":
        await state.update_data(choice="name")
        await m.reply("👥 Digite o novo nome da empresa:", reply_markup=return_to_menu)
        await ChangeInfo.next()
    elif m.text == "🧑‍💼 Nome completo":
        await state.update_data(choice="name")
        await m.reply("🧑‍💼 Digite o nome completo:", reply_markup=return_to_menu)
        await ChangeInfo.next()
    elif m.text == "📬 Endereço":
        await state.update_data(choice="address")
        await m.reply("📬 Digite o novo endereço:", reply_markup=return_to_menu)
        await ChangeInfo.next()
    elif m.text == "📱 Número":
        await state.update_data(choice="number")
        await m.reply("📱 Digite o novo número:", reply_markup=return_to_menu)
        await ChangeInfo.next()
    elif m.text == "✖️ Cancelar":
        await state.finish()
        await personal_profile(m=m, repo=repo)


async def new_info(m: Message, repo: Repo, state: FSMContext):
    async with state.proxy() as data:
        data['new_info'] = m.text
        change_user = data
    await customer_changed_profile_data(m=m, customer_id=m.chat.id, customer_state_data=change_user, repo=repo)
    await repo.edit_customer_column(userid=m.chat.id, column=change_user['choice'], data=change_user['new_info'])
    await m.reply(text="👨‍💻 Perfil atualizado!")
    await state.finish()
    await personal_profile(m=m, repo=repo)
