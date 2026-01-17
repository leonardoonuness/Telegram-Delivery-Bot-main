import calendar
from datetime import datetime, timedelta

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from tgbot.keyboards.inline.customer.callback_data import calendar_callback


def eng_to_rus_month_name(month_name: str):
    if month_name == "January":
        return "Janeiro"
    elif month_name == "February":
        return "Fevereiro"
    elif month_name == "March":
        return "Março"
    elif month_name == "April":
        return "Abril"
    elif month_name == "May":
        return "Maio"
    elif month_name == "June":
        return "Junho"
    elif month_name == "July":
        return "Julho"
    elif month_name == "August":
        return "Agosto"
    elif month_name == "September":
        return "Setembro"
    elif month_name == "October":
        return "Outubro"
    elif month_name == "November":
        return "Novembro"
    elif month_name == "December":
        return "Dezembro"


def create_calendar(year=datetime.now().year, month=datetime.now().month):
    """
    Cria um teclado inline com o ano e mês informados
    :param int year: Ano a ser usado no calendário, se None usa o ano atual.
    :param int month: Mês a ser usado no calendário, se None usa o mês atual.
    :return: Retorna um objeto InlineKeyboardMarkup com o calendário.
    """
    inline_kb = InlineKeyboardMarkup(row_width=7)
    ignore_callback = calendar_callback.new("IGNORE", year, month, 0)  # para botões sem ação

    # Primeira linha - Mês e Ano
    inline_kb.row()
    inline_kb.insert(InlineKeyboardButton("<", callback_data=calendar_callback.new("PREV-YEAR", year, month, 1)))
    inline_kb.insert(
        InlineKeyboardButton(
            f'{eng_to_rus_month_name(calendar.month_name[month])} {str(year)}',
            callback_data=ignore_callback
        )
    )
    inline_kb.insert(InlineKeyboardButton(">", callback_data=calendar_callback.new("NEXT-YEAR", year, month, 1)))

    # Segunda linha - Dias da semana
    inline_kb.row()
    for day in ["Seg.", "Ter.", "Qua.", "Qui.", "Sex.", "Sáb.", "Dom."]:
        inline_kb.insert(InlineKeyboardButton(day, callback_data=ignore_callback))

    # Linhas do calendário - Dias do mês
    month_calendar = calendar.monthcalendar(year, month)
    for week in month_calendar:
        inline_kb.row()
        for day in week:
            if day == 0:
                inline_kb.insert(InlineKeyboardButton(" ", callback_data=ignore_callback))
            else:
                inline_kb.insert(
                    InlineKeyboardButton(
                        str(day),
                        callback_data=calendar_callback.new("DAY", year, month, day)
                    )
                )

    # Última linha - Botões de navegação
    inline_kb.row()
    inline_kb.insert(InlineKeyboardButton("<", callback_data=calendar_callback.new("PREV-MONTH", year, month, day)))
    inline_kb.insert(InlineKeyboardButton(" ", callback_data=ignore_callback))
    inline_kb.insert(InlineKeyboardButton(">", callback_data=calendar_callback.new("NEXT-MONTH", year, month, day)))

    return inline_kb


async def process_calendar_selection(query, data):
    """
    Processa o callback_query. Este método gera um novo calendário
    quando o usuário navega para frente ou para trás.
    Deve ser chamado dentro de um CallbackQueryHandler.
    :param query: callback_query fornecido pelo CallbackQueryHandler
    :param data: callback_data (dict) definido pelo calendar_callback
    :return: Retorna uma tupla (Boolean, datetime), indicando se uma data foi selecionada
             e retornando a data caso positivo.
    """
    return_data = (False, None)
    temp_date = datetime(int(data['year']), int(data['month']), 1)

    # Processa botões sem ação
    if data['act'] == "IGNORE":
        await query.answer(cache_time=60)

    # Usuário selecionou um dia
    elif data['act'] == "DAY":
        await query.message.delete_reply_markup()  # remove o teclado inline
        return_data = True, datetime(int(data['year']), int(data['month']), int(data['day']))

    # Usuário navega para o ano anterior
    elif data['act'] == "PREV-YEAR":
        prev_date = temp_date - timedelta(days=365)
        await query.message.edit_reply_markup(
            create_calendar(int(prev_date.year), int(prev_date.month))
        )

    # Usuário navega para o próximo ano
    elif data['act'] == "NEXT-YEAR":
        next_date = temp_date + timedelta(days=365)
        await query.message.edit_reply_markup(
            create_calendar(int(next_date.year), int(next_date.month))
        )

    # Usuário navega para o mês anterior
    elif data['act'] == "PREV-MONTH":
        prev_date = temp_date - timedelta(days=1)
        await query.message.edit_reply_markup(
            create_calendar(int(prev_date.year), int(prev_date.month))
        )

    # Usuário navega para o próximo mês
    elif data['act'] == "NEXT-MONTH":
        next_date = temp_date + timedelta(days=31)
        await query.message.edit_reply_markup(
            create_calendar(int(next_date.year), int(next_date.month))
        )

    else:
        await query.message.answer("Algo deu errado!")

    # Quando o usuário seleciona um dia, retornamos a data
    return return_data
