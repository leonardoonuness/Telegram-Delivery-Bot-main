from aiogram import Dispatcher
from aiogram.enums import ChatType


from tgbot.handlers.admin.broadcast import broadcast_start
from tgbot.handlers.admin.couriers_interaction import (
    list_of_available_couriers, show_chosen_page_couriers,
    courier_action, add_courier, show_courier, courier_id, courier_fio,
    courier_number, courier_passport_main, courier_passport_registration,
    courier_driving_license_front, courier_driving_license_back, courier_choice
)
from tgbot.handlers.admin.get_courier import get_courier
from tgbot.handlers.admin.get_customer import get_customer
from tgbot.handlers.admin.get_order import get_order
from tgbot.handlers.admin.manage_bot import manage_bot
from tgbot.handlers.admin.managers_interaction import (
    list_of_available_managers, show_chosen_page_managers,
    manager_action, add_manager, show_manager, manager_id,
    manager_fio, manager_number, manager_choice
)
from tgbot.handlers.admin.partners_interaction import (
    list_of_available_partners, show_chosen_page_partners,
    add_partner, show_partner, partner_action,
    partner_city, partner_id, partner_choice,
    activate_partner, deactivate_partner
)
from tgbot.handlers.admin.servers_stats import servers_stats
from tgbot.handlers.admin.setting_groups import setting_groups
from tgbot.handlers.admin.start import start
from tgbot.handlers.admin.statistics import statistics
from tgbot.keyboards.inline.admin.callback_data import partner, manager, courier
from tgbot.keyboards.inline.customer.callback_data import (
    pagination_call, show_partner_data, show_manager_data, show_courier_data
)
from tgbot.models.role import UserRole
from tgbot.states.admin.new_courier import NewCourier
from tgbot.states.admin.new_manager import NewManager
from tgbot.states.admin.new_partner import NewPartner


def register_admin(dp: Dispatcher):
    dp.register_message_handler(start, commands=["start", "menu"], is_admin=True, chat_type=ChatType.PRIVATE)
    dp.register_message_handler(
        start,
        text="🏠 Voltar ao menu",
        state="*",
        is_admin=True,
        chat_type=ChatType.PRIVATE
    )

    dp.register_message_handler(
        statistics,
        text="📈 Estatísticas",
        is_admin=True,
        chat_type=ChatType.PRIVATE
    )

    # Gerenciamento de parceiros
    dp.register_message_handler(
        list_of_available_partners,
        text="🤝 Parceiros",
        is_admin=True,
        chat_type=ChatType.PRIVATE
    )
    dp.register_callback_query_handler(show_chosen_page_partners, pagination_call.filter(key="partners"))
    dp.register_callback_query_handler(partner_action, partner.filter())
    dp.register_callback_query_handler(add_partner, show_partner_data.filter(partner_id="add"))
    dp.register_callback_query_handler(show_partner, show_partner_data.filter())
    dp.register_message_handler(partner_city, state=NewPartner.city, is_admin=True, chat_type=ChatType.PRIVATE)
    dp.register_message_handler(partner_id, state=NewPartner.admin_id, is_admin=True, chat_type=ChatType.PRIVATE)
    dp.register_message_handler(partner_choice, state=NewPartner.choice, is_admin=True, chat_type=ChatType.PRIVATE)

    # Gerenciamento de gerentes
    dp.register_message_handler(
        list_of_available_managers,
        text="👨‍💼 Gerentes",
        is_admin=True,
        chat_type=ChatType.PRIVATE
    )
    dp.register_callback_query_handler(show_chosen_page_managers, pagination_call.filter(key="managers"))
    dp.register_callback_query_handler(manager_action, manager.filter())
    dp.register_callback_query_handler(add_manager, show_manager_data.filter(manager_id="add"))
    dp.register_callback_query_handler(show_manager, show_manager_data.filter())
    dp.register_message_handler(manager_id, state=NewManager.manager_id, is_admin=True, chat_type=ChatType.PRIVATE)
    dp.register_message_handler(manager_fio, state=NewManager.fio, is_admin=True, chat_type=ChatType.PRIVATE)
    dp.register_message_handler(manager_number, state=NewManager.number, is_admin=True, chat_type=ChatType.PRIVATE)
    dp.register_message_handler(manager_choice, state=NewManager.choice, is_admin=True, chat_type=ChatType.PRIVATE)

    # Gerenciamento de entregadores
    dp.register_message_handler(
        list_of_available_couriers,
        text="🚚 Entregadores",
        is_admin=True,
        chat_type=ChatType.PRIVATE
    )
    dp.register_callback_query_handler(show_chosen_page_couriers, pagination_call.filter(key="couriers"))
    dp.register_callback_query_handler(courier_action, courier.filter())
    dp.register_callback_query_handler(add_courier, show_courier_data.filter(courier_id="add"))
    dp.register_callback_query_handler(show_courier, show_courier_data.filter())
    dp.register_message_handler(courier_id, state=NewCourier.id, is_admin=True, chat_type=ChatType.PRIVATE)
    dp.register_message_handler(courier_fio, state=NewCourier.name, is_admin=True, chat_type=ChatType.PRIVATE)
    dp.register_message_handler(courier_number, state=NewCourier.number, is_admin=True, chat_type=ChatType.PRIVATE)
    dp.register_message_handler(
        courier_passport_main,
        state=NewCourier.passport_main,
        content_types=['photo'],
        is_admin=True,
        chat_type=ChatType.PRIVATE
    )
    dp.register_message_handler(
        courier_passport_registration,
        state=NewCourier.passport_registration,
        content_types=['photo'],
        is_admin=True,
        chat_type=ChatType.PRIVATE
    )
    dp.register_message_handler(
        courier_driving_license_front,
        state=NewCourier.driving_license_front,
        content_types=['photo'],
        is_admin=True,
        chat_type=ChatType.PRIVATE
    )
    dp.register_message_handler(
        courier_driving_license_back,
        state=NewCourier.driving_license_back,
        content_types=['photo'],
        is_admin=True,
        chat_type=ChatType.PRIVATE
    )
    dp.register_message_handler(courier_choice, state=NewCourier.choice, is_admin=True, chat_type=ChatType.PRIVATE)

    # Gerenciamento do bot
    dp.register_message_handler(manage_bot, text="🤖 Gerenciar bot", chat_type=ChatType.PRIVATE)
    dp.register_message_handler(
        activate_partner,
        text="✅ Ativar bot",
        chat_type=ChatType.PRIVATE,
        is_admin=True
    )
    dp.register_message_handler(
        deactivate_partner,
        text="❌ Desativar bot",
        chat_type=ChatType.PRIVATE,
        is_admin=True
    )

    # Transmissão
    dp.register_message_handler(
        broadcast_start,
        text="📢 Envio em massa",
        state='*',
        is_admin=True,
        chat_type=ChatType.PRIVATE
    )

    # Outros comandos
    dp.register_message_handler(
        servers_stats,
        text="⚙️ Status do servidor",
        is_admin=True,
        chat_type=ChatType.PRIVATE
    )
    dp.register_message_handler(
        setting_groups,
        commands=["setting_groups"],
        is_admin=True,
        chat_type=ChatType.PRIVATE
    )

    dp.register_message_handler(
        get_courier,
        commands=["entregador"],
        role=[UserRole.ADMIN, UserRole.MANAGER],
        chat_type=[ChatType.PRIVATE, ChatType.SUPERGROUP]
    )
    dp.register_message_handler(
        get_order,
        commands=["pedido"],
        role=[UserRole.ADMIN, UserRole.MANAGER],
        chat_type=[ChatType.PRIVATE, ChatType.SUPERGROUP]
    )
    dp.register_message_handler(
        get_customer,
        commands=["cliente"],
        role=[UserRole.ADMIN, UserRole.MANAGER],
        chat_type=[ChatType.PRIVATE, ChatType.SUPERGROUP]
    )
