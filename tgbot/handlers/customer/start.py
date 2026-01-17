from aiogram.dispatcher import FSMContext
from aiogram.types import Message

from tgbot.keyboards.default.customer.main_menu import main_menu
from tgbot.keyboards.default.customer.who_are_you import who_are_you
from tgbot.services.repository import Repo
from tgbot.states.customer.registration import RegistrationUser


async def start(m: Message, repo: Repo, state: FSMContext = None):
    referral = m.get_args()
    if state is not None:
        await state.finish()
    is_user_exists = await repo.is_customer_exists(user_id=m.chat.id)

    if is_user_exists:
        await m.answer(text="Menu Principal",
                       reply_markup=await main_menu(reg=True))
    else:
        if referral == "" or referral is None:
            await m.answer(text=f"""Olá do CHEGOJA.DELIVERY!

Trabalhamos com entrega de diversos produtos: <b>Flores</b>, <b>Comida</b>, <b>Documentos</b> e <b>muito mais</b>!
Atendemos empresas e pessoas físicas!
Disponibilizamos Mapa de preços e suporte 24h!
Registre-se e faça seu pedido hoje mesmo!""",
                           parse_mode="html")
            await m.answer(
                text="Menu Principal",
                reply_markup=await main_menu(reg=is_user_exists)
            )
        else:
            await RegistrationUser.first()
            await m.answer(text=f"""Olá do CHEGOJA.DELIVERY!

Trabalhamos com entrega de diversos produtos: <b>Flores</b>, <b>Comida</b>, <b>Documentos</b> e <b>muito mais</b>!
Atendemos empresas e pessoas físicas!

Você foi convidado por {referral}""")
            await m.answer(
                    text="Registrar-se como <b>Empresa</b>, <b>Pessoa Física</b> ou <b>Se tornar entregador</b>?",
                    reply_markup=who_are_you)
