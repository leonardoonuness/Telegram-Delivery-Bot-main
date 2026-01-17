from aiogram import Bot

from tgbot.config import load_config
from tgbot.services.repository import Repo


async def send_stats(bot: Bot, day: bool, repo: Repo):  # @TODO envio para todos os parceiros
    config = load_config("bot.ini")
    for partner in await repo.get_partners(with_main=True):
        if day:
            orders = await repo.get_orders_count(city=partner['city'], date_range="day")
            if len(orders) > 0:
                day_count = orders[0]['count']

                couriers_stats = {}
                for order in orders:
                    if order['courierid'] is not None:
                        if order['courierid'] in couriers_stats:
                            couriers_stats[order['courierid']] += 1
                        else:
                            couriers_stats[order['courierid']] = 1

                if len(couriers_stats) > 0:
                    sorted(couriers_stats.items(), key=lambda x: x[1], reverse=True)
                    first_courier_from_list = next(iter(couriers_stats))
                    courier_of_the_day = await repo.get_courier(userid=first_courier_from_list)
                    courier_of_the_day = f"{courier_of_the_day['name']}\n<b>№{courier_of_the_day['id']}</b>"

                    message_to_send = f"""<b>Resumo do dia!</b>
        
📦 Total de pedidos no dia: <b>{day_count}</b>
Entregador do dia: <b>{courier_of_the_day}</b>
        
Estatísticas dos entregadores:
        """

                    i = 1
                    for courier in couriers_stats:
                        courier_data = await repo.get_courier(userid=courier)
                        message_to_send += f"{i}. {courier_data['name']} (№{courier_data['id']}) - {couriers_stats[courier]}\n"
                        i += 1
                else:
                    message_to_send = f"""<b>Resumo do dia!</b>

📦 Total de pedidos no dia: <b>{day_count}</b>
    
<code>Sem estatísticas de entregadores</code>"""
            else:
                message_to_send = f"""<b>Resumo do dia!</b>
                
📦 Total de pedidos no dia: Nenhum pedido"""
            await bot.send_message(chat_id=config.tg_bot.orders_group, text=message_to_send)

        else:
            orders = await repo.get_orders_count(city=partner['city'], date_range="week")
            if len(orders) > 0:
                day_count = orders[0]['count']

                couriers_stats = {}
                for order in orders:
                    if order['courierid'] is not None:
                        if order['courierid'] in couriers_stats:
                            couriers_stats[order['courierid']] += 1
                        else:
                            couriers_stats[order['courierid']] = 1

                if len(couriers_stats) > 0:
                    sorted(couriers_stats.items(), key=lambda x: x[1], reverse=True)
                    first_courier_from_list = next(iter(couriers_stats))
                    courier_of_the_week = await repo.get_courier(userid=first_courier_from_list)
                    courier_of_the_week = f"{courier_of_the_week['name']}\n<b>№{courier_of_the_week['id']}</b>"

                    message_to_send = f"""<b>Resumo da semana!</b>
    
📦 Total de pedidos na semana: <b>{day_count}</b>
Entregador da semana: <b>{courier_of_the_week}</b>
    
Estatísticas dos entregadores:
                """

                    i = 1
                    for courier in couriers_stats:
                        courier_data = await repo.get_courier(userid=courier)
                        message_to_send += f"{i}. {courier_data['name']} (№{courier_data['id']}) - {couriers_stats[courier]}\n"
                        i += 1
                else:
                    message_to_send = f"""<b>Resumo da semana!</b>
    
📦 Total de pedidos na semana: <b>{day_count}</b>
    
<i>Sem estatísticas de entregadores</i>"""
            else:
                message_to_send = f"""<b>Resumo da semana!</b>
📦 Total de pedidos na semana: Nenhum pedido"""
            await bot.send_message(chat_id=config.tg_bot.orders_group, text=message_to_send)
