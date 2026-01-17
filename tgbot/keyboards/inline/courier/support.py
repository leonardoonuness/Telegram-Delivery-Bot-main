import random

from aiogram.dispatcher import FSMContext
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from tgbot.keyboards.inline.manager.callback_data import support_callback, cancel_support_callback
from tgbot.services.repository import Repo


async def check_support_available(support_id, state: FSMContext):
    state = await state.storage.get_data(chat=support_id, user=support_id)
    if str(state) == "in_support":
        return
    else:
        return support_id


async def get_support_manager(state: FSMContext, repo: Repo, city: str):
    support_ids = await repo.get_managers_list(city=city)
    random.shuffle(support_ids)
    for support_id in support_ids:
        # Verificamos se o operador não está ocupado no momento
        support_id = await check_support_available(support_id, state=state)

        # Se encontramos um disponível, retornamos
        if support_id:
            return support_id
    else:
        return


async def support_keyboard(messages, repo: Repo, city: str, state: FSMContext, user_id=None):
    if user_id:
        # Se o segundo ID foi informado, este botão é para o operador

        contact_id = int(user_id)
        as_user = "no"
        text = "Responder ao usuário"

    else:
        # Se o segundo ID não foi informado, este botão é para o usuário
        # e precisamos selecionar um operador disponível

        manager_data = await get_support_manager(state=state, repo=repo, city=city)
        if manager_data is None:
            return False
        contact_id = manager_data['userid']
        as_user = "yes"
        if messages == "many" and contact_id is None:
            # Se não encontramos operador disponível, encerramos
            return False
        text = "Falar com o operador"

    keyboard = InlineKeyboardMarkup()
    keyboard.add(
        InlineKeyboardButton(
            text=text,
            callback_data=support_callback.new(
                messages=messages,
                user_id=contact_id,
                as_user=as_user
            )
        )
    )

    if messages == "many":
        # Adiciona botão para encerrar a sessão de suporte
        keyboard.add(
            InlineKeyboardButton(
                text="Encerrar sessão",
                callback_data=cancel_support_callback.new(
                    user_id=contact_id
                )
            )
        )
    return keyboard


def cancel_support(user_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Encerrar sessão",
                    callback_data=cancel_support_callback.new(
                        user_id=user_id
                    )
                )
            ]
        ]
    )
