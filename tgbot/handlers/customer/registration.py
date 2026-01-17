from aiogram.dispatcher import FSMContext
from aiogram.types import Message, CallbackQuery
from aiogram.utils.exceptions import MessageNotModified

from tgbot.handlers.customer.start import start
from tgbot.keyboards.default.customer.main_menu import main_menu as user_main_menu
from tgbot.keyboards.default.customer.return_to_menu import return_to_menu
from tgbot.keyboards.default.customer.send_number import ask_phone_number
from tgbot.keyboards.default.customer.who_are_you import who_are_you
from tgbot.keyboards.inline.customer.pagination import get_pages_keyboard
from tgbot.services.repository import Repo
from tgbot.states.customer.registration import RegistrationUser, RegistrationCourier


async def reg_starts(m: Message, state: FSMContext, referral=None):
    await m.answer(text="Registrar-se como <b>Empresa</b>, <b>Pessoa Física</b> ou <b>Se tornar um entregador</b>?",
                   reply_markup=who_are_you)
    await RegistrationUser.first()


# tipo de usuário
async def reg_type(m: Message, repo: Repo, state: FSMContext):
    if m.text == "👥 Empresa":
        await state.update_data(type="Empresa")
        await m.reply(text="Digite o <b>nome da sua empresa</b>:", reply_markup=return_to_menu)
        await RegistrationUser.next()
    elif m.text == "👨‍💻 Pessoa Física":
        await state.update_data(type='Pessoa Física')
        await m.reply(text="🧑‍💼 Digite seu <b>nome completo</b>:", reply_markup=return_to_menu)
        await RegistrationUser.next()
    elif m.text == "🚚 Se tornar entregador":
        await m.reply(text="🧑‍💼 Digite seu <b>nome completo</b>:", reply_markup=return_to_menu)
        await RegistrationCourier.first()
    else:
        is_user_exists = await repo.is_customer_exists(user_id=m.chat.id)
        await m.answer(text="Menu Principal", reply_markup=await user_main_menu(reg=is_user_exists))
        await state.finish()


async def reg_name(m: Message, repo: Repo, state: FSMContext):
    if m.text == "Voltar ao menu":
        is_user_exists = await repo.is_customer_exists(user_id=m.chat.id)
        await m.answer(text="Menu Principal", reply_markup=await user_main_menu(reg=is_user_exists))
        await state.finish()
    else:
        async with state.proxy() as data:
            data['name'] = m.text

        cities_list = await repo.get_available_cities()
        if len(cities_list) > 0:
            await m.reply(text="📬 Escolha sua cidade na lista",
                          reply_markup=await get_pages_keyboard(array=cities_list, width=2, items_per_page=10,
                                                                key="cities"))
            await RegistrationUser.next()
        else:
            await m.answer(text="No momento, nenhuma cidade está ativa. O registro será cancelado.")
            await start(m, repo, state)


async def show_chosen_page(c: CallbackQuery, callback_data: dict, repo: Repo):
    cities_list = await repo.get_available_cities()
    current_page = int(callback_data.get("page"))

    try:
        await c.message.edit_reply_markup(
            await get_pages_keyboard(cities_list, width=2, items_per_page=10, page=current_page, key="cities"))
        await c.answer()
    except MessageNotModified:
        await c.answer(text="Página não alterada")


async def set_city(c: CallbackQuery, callback_data: dict, state: FSMContext):
    async with state.proxy() as data:
        data['city'] = callback_data['city_name'].lower()
        user_type = data['type']
    await c.answer(text=f"Cidade selecionada: {callback_data['city_name']}")
    if user_type == "Empresa":
        await c.message.edit_text(text="📬 Digite o <b>endereço da empresa</b>:")
    else:
        await c.message.edit_text(text="📬 Digite seu <b>endereço</b>:\n"
                                       "<i>Exemplo: Rua das Flores, 123</i>")
    await RegistrationUser.next()


async def reg_address(m: Message, repo: Repo, state: FSMContext):
    if m.text == "Voltar ao menu":
        is_user_exists = await repo.is_customer_exists(user_id=m.chat.id)
        await m.answer(text="Menu Principal", reply_markup=await user_main_menu(reg=is_user_exists))
        await state.finish()
    else:
        async with state.proxy() as data:
            data['address'] = m.text
            user_type = data['type']

        if user_type == "Empresa":
            await m.reply(text="📱️ Digite o <b>telefone da empresa</b>:",
                          reply_markup=return_to_menu)
        else:
            await m.reply(text="📱️ Digite seu <b>número de telefone</b> ou clique no botão abaixo:",
                          reply_markup=ask_phone_number)
        await RegistrationUser.next()


async def reg_number(m: Message, repo: Repo, state: FSMContext):
    if m.text == "Voltar ao menu":
        is_user_exists = await repo.is_customer_exists(user_id=m.chat.id)
        await m.answer(text="Menu Principal", reply_markup=await user_main_menu(reg=is_user_exists))
        await state.finish()
    else:
        if m.contact is not None:
            phone_number = m.contact.phone_number
        else:
            phone_number = m.text
        async with state.proxy() as data:
            data['number'] = phone_number

        await repo.add_customer(userid=m.chat.id, user_type=data['type'], name=data['name'],
                                city=data['city'], address=data['address'], number=data['number'])
        await state.finish()
        await m.answer(text="👋 Registro concluído!\nAgora você pode criar um pedido.")
        await m.answer(text="Menu Principal", reply_markup=await user_main_menu(reg=True))
