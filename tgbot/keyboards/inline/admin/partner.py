from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from tgbot.keyboards.inline.admin.callback_data import partner


async def partner_kb(partner_data):
    markup = InlineKeyboardMarkup()
    if partner_data['working'] is False:
        markup.add(InlineKeyboardButton(
            text="✅ Ativar",
            callback_data=partner.new(
                partner_id=partner_data['userid'],
                action="activate"
            )
        ))
    else:
        markup.add(InlineKeyboardButton(
            text="❌ Desativar",
            callback_data=partner.new(
                partner_id=partner_data['userid'],
                action="deactivate"
            )
        ))
    markup.add(InlineKeyboardButton(
        text="🗑️ Excluir parceiro",
        callback_data=partner.new(
            partner_id=partner_data['userid'],
            action="delete"
        )
    ))
    markup.add(InlineKeyboardButton(
        text="🤝 Voltar à lista de parceiros",
        callback_data=partner.new(
            partner_id="to_partners",
            action="to_partners"
        )
    ))
    return markup
