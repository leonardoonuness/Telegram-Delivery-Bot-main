from aiogram import Dispatcher
from aiogram.types import ChatType

from tgbot.handlers.customer.change_profile_data import change_user_data, user_choice, new_info
from tgbot.handlers.customer.delete_profile import delete_profile, delete_profile_yes, delete_profile_no
from tgbot.handlers.customer.get_id import get_my_id
from tgbot.handlers.customer.order import order_starts, order_all_info, order_time, order_other_details, \
    order_user_choice, order_date
from tgbot.handlers.customer.orders_interaction import list_of_available_orders, show_chosen_page, show_item
from tgbot.handlers.customer.our_services import our_services
from tgbot.handlers.customer.personal_profile import personal_profile
from tgbot.handlers.customer.price_map import price_map
from tgbot.handlers.customer.registration import *
from tgbot.handlers.customer.start import *
from tgbot.handlers.customer.tech_support import *
from tgbot.keyboards.inline.customer.callback_data import calendar_callback, pagination_call, show_item_data, \
    registration_city
from tgbot.models.role import UserRole
from tgbot.states.customer.change_info import ChangeInfo
from tgbot.states.customer.delete_profile import DeleteAccount
from tgbot.states.customer.order import Order


def register_customer(dp: Dispatcher):
    # iniciar / menu
    dp.register_message_handler(start, commands=["start", "menu"], state="*", role=UserRole.USER,
                                chat_type=ChatType.PRIVATE)
    dp.register_message_handler(start, text="🏠 Voltar ao menu", state="*",
                                chat_type=ChatType.PRIVATE)

    # registrar usuário
    dp.register_message_handler(reg_starts, text="✍️ Registrar-se",
                                role=UserRole.USER, chat_type=ChatType.PRIVATE)
    dp.register_message_handler(reg_type, content_types=['text'], state=RegistrationUser.type,
                                role=UserRole.USER,
                                chat_type=ChatType.PRIVATE)
    dp.register_message_handler(reg_name, content_types=['text'], state=RegistrationUser.name,
                                role=UserRole.USER,
                                chat_type=ChatType.PRIVATE)
    dp.register_callback_query_handler(show_chosen_page, pagination_call.filter(key="cities"), role=UserRole.USER, state=RegistrationUser.city)
    dp.register_callback_query_handler(set_city, registration_city.filter(), role=UserRole.USER,
                                       state=RegistrationUser.city)
    dp.register_message_handler(reg_address, content_types=['text'], state=RegistrationUser.address,
                                role=UserRole.USER,
                                chat_type=ChatType.PRIVATE)
    dp.register_message_handler(reg_number, content_types=['text', 'contact'], state=RegistrationUser.number,
                                role=UserRole.USER,
                                chat_type=ChatType.PRIVATE)

    # novo pedido
    dp.register_message_handler(order_starts, text="🚩 Criar pedido", role=UserRole.USER,
                                chat_type=ChatType.PRIVATE)
    dp.register_message_handler(order_all_info, state=Order.all_info, role=UserRole.USER,
                                chat_type=ChatType.PRIVATE)
    dp.register_callback_query_handler(order_date, calendar_callback.filter(), state=Order.order_date,
                                       role=UserRole.USER,
                                       chat_type=ChatType.PRIVATE)
    dp.register_message_handler(order_time, state=Order.order_time, role=UserRole.USER,
                                chat_type=ChatType.PRIVATE)
    dp.register_message_handler(order_other_details, state=Order.other_details, role=UserRole.USER,
                                chat_type=ChatType.PRIVATE)
    dp.register_message_handler(order_user_choice, state=Order.user_choice, role=UserRole.USER,
                                chat_type=ChatType.PRIVATE)

    # perfil pessoal
    dp.register_message_handler(personal_profile, text="👨‍💻 Perfil pessoal", role=UserRole.USER,
                                chat_type=ChatType.PRIVATE)

    # pedidos do cliente
    dp.register_message_handler(list_of_available_orders, text="📦 Meus pedidos", role=UserRole.USER)
    dp.register_callback_query_handler(show_chosen_page, pagination_call.filter(key="items"), role=UserRole.USER)
    dp.register_callback_query_handler(show_item, show_item_data.filter(), role=UserRole.USER)

    # alterar dados do usuário
    dp.register_message_handler(change_user_data, text="📋 Alterar dados", role=UserRole.USER,
                                chat_type=ChatType.PRIVATE)
    dp.register_message_handler(delete_profile, text="🔨 Excluir perfil", role=UserRole.USER,
                                chat_type=ChatType.PRIVATE)
    dp.register_message_handler(delete_profile_yes, text="✅ Sim, tenho certeza", role=UserRole.USER,
                                state=DeleteAccount.choice,
                                chat_type=ChatType.PRIVATE)
    dp.register_message_handler(delete_profile_no, text="✖️ Não, mudei de ideia", role=UserRole.USER,
                                state=DeleteAccount.choice,
                                chat_type=ChatType.PRIVATE)
    dp.register_message_handler(user_choice, state=ChangeInfo.choice, role=UserRole.USER,
                                chat_type=ChatType.PRIVATE)
    dp.register_message_handler(new_info, state=ChangeInfo.new_info, role=UserRole.USER,
                                chat_type=ChatType.PRIVATE)

    # mapa de preços
    dp.register_message_handler(price_map, text="🗺️ Mapa de preços de entrega", role=UserRole.USER,
                                chat_type=ChatType.PRIVATE)

    # suporte técnico
    dp.register_message_handler(tech_support, text="🙋 Suporte técnico", role=UserRole.USER,
                                chat_type=ChatType.PRIVATE)

    # nossos serviços
    dp.register_message_handler(our_services, text="🚀 Nossos serviços", role=UserRole.USER,
                                chat_type=ChatType.PRIVATE)

    # obter ID
    dp.register_message_handler(get_my_id, commands=['id'],
                                role=[UserRole.USER, UserRole.COURIER, UserRole.MANAGER, UserRole.ADMIN])
