import asyncio
import logging
import asyncpg
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from apscheduler.schedulers.asyncio import AsyncIOScheduler

# aiogram-dialog 2.x
from aiogram_dialog import Dialog, Window, setup_dialogs
from aiogram_dialog.widgets.text import Const
from aiogram_dialog.widgets.kbd import Button

# Seus módulos
from tgbot.config import load_config
from tgbot.filters.role import RoleFilter, AdminFilter
from tgbot.handlers.admin import register_admin
from tgbot.handlers.admin.broadcast import broadcast
from tgbot.handlers.courier import register_courier
from tgbot.handlers.customer import register_customer
from tgbot.handlers.groups import register_group
from tgbot.handlers.manager import register_manager
from tgbot.middlewares.db import DbMiddleware
from tgbot.middlewares.role import RoleMiddleware
from tgbot.middlewares.support import SupportMiddleware
from tgbot.middlewares.throttling import ThrottlingMiddleware
from tgbot.services import repository
from tgbot.services.stats_sender import send_stats

logger = logging.getLogger(__name__)

# ---------------------------
# Banco de dados
# ---------------------------
async def create_pool(user, password, database, host):
    return await asyncpg.create_pool(user=user, password=password, database=database, host=host)

# ---------------------------
# Função principal
# ---------------------------
async def main():
    # Config logging
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    )
    logging.getLogger("aiogram_dialog").setLevel(logging.DEBUG)
    logger.info("Starting bot")

    # Carregar configuração
    config = load_config("bot.ini")

    # Armazenamento de estado
    storage = MemoryStorage()  # para Aiogram FSM

    # Pool de DB
    pool = await create_pool(
        user=config.db.user,
        password=config.db.password,
        database=config.db.database,
        host=config.db.host
    )

    # Bot & Dispatcher
    bot = Bot(token=config.tg_bot.token, parse_mode='html')
    dp = Dispatcher(storage=storage)

    # ---------------------------
    # Setup aiogram-dialog
    # ---------------------------
    # Exemplo de dialog broadcast
    broadcast_dialog = Dialog(
        Window(
            Const("Mensagem de broadcast"),
            Button(Const("OK"), id="ok"),
            state=None  # Substitua pelo seu estado real, se tiver
        )
    )
    setup_dialogs(dp)
    dp.include_router(broadcast_dialog)

    # ---------------------------
    # Middlewares e filtros
    # ---------------------------
    dp.middleware.setup(ThrottlingMiddleware(limit=.5))
    dp.middleware.setup(DbMiddleware(pool))
    dp.middleware.setup(RoleMiddleware())
    dp.middleware.setup(SupportMiddleware(Dispatcher=dp))
    dp.filters_factory.bind(RoleFilter)
    dp.filters_factory.bind(AdminFilter)

    # ---------------------------
    # Registrando handlers
    # ---------------------------
    register_admin(dp)
    register_manager(dp)
    register_courier(dp)
    register_customer(dp)
    register_group(dp)

    # ---------------------------
    # APScheduler
    # ---------------------------
    scheduler = AsyncIOScheduler(timezone='Europe/Moscow')
    scheduler.add_job(
        send_stats,
        'cron',
        args=(bot, True, repository.Repo(pool)),
        hour=23,
        minute=0,
        replace_existing=True
    )
    scheduler.start()  # start dentro do loop async

    # ---------------------------
    # Start bot
    # ---------------------------
    try:
        await dp.start_polling()
    finally:
        await bot.session.close()

# ---------------------------
# Executa o bot
# ---------------------------
if __name__ == '__main__':
    asyncio.run(main())
