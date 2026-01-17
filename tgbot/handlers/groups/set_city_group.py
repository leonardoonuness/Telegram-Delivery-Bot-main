from aiogram.types import Message

from tgbot.services.repository import Repo


async def set_orders_group(m: Message, repo: Repo):
    city_data = await repo.get_partner(userid=m.from_user.id)
    await repo.set_group_id(group_type='ordersgroupid', group_id=m.chat.id, city=city_data['city'])
    await m.answer(
        text=f"✅ O grupo <b>{m.chat.title}</b> foi definido como grupo de <b>pedidos recebidos</b> da cidade <b>{city_data['city'].title()}</b>."
    )


async def set_couriers_group(m: Message, repo: Repo):
    city_data = await repo.get_partner(userid=m.from_user.id)
    await repo.set_group_id(group_type='couriersgroupid', group_id=m.chat.id, city=city_data['city'])
    await m.answer(
        text=f"✅ O grupo <b>{m.chat.title}</b> foi definido como grupo de <b>cadastro de entregadores</b> da cidade <b>{city_data['city'].title()}</b>."
    )


async def set_events_group(m: Message, repo: Repo):
    city_data = await repo.get_partner(userid=m.from_user.id)
    await repo.set_group_id(group_type='eventsgroupid', group_id=m.chat.id, city=city_data['city'])
    await m.answer(
        text=f"✅ O grupo <b>{m.chat.title}</b> foi definido como <b>grupo de eventos</b> da cidade <b>{city_data['city'].title()}</b>."
    )
