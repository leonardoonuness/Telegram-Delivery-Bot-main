import asyncio

from aiogram import Bot
from aiogram.utils import exceptions

from bot import logger
from tgbot.services.repository import Repo


async def send_photo(bot: Bot, repo: Repo, user_id: int, photo, caption: str,
                     disable_notification: bool = False):
    """
    Envio seguro de mídia (broadcast)
    :param repo:
    :param bot:
    :param caption:
    :param photo:
    :param user_id:
    :param disable_notification:
    :return:
    """
    try:
        await bot.send_photo(
            chat_id=user_id,
            photo=photo,
            caption=caption,
            disable_notification=disable_notification
        )
    except exceptions.BotBlocked:
        logger.error(f"Usuário [ID:{user_id}]: O bot foi bloqueado pelo usuário")
        await repo.delete_customer(user_id)
    except exceptions.ChatNotFound:
        logger.error(f"Usuário [ID:{user_id}]: ID de usuário inválido")
    except exceptions.RetryAfter as e:
        logger.error(
            f"Usuário [ID:{user_id}]: Limite de envio atingido. Aguardando {e.timeout} segundos."
        )
        await asyncio.sleep(e.timeout)
        return await send_photo(
            bot=bot,
            repo=repo,
            user_id=user_id,
            photo=photo,
            caption=caption,
            disable_notification=disable_notification
        )  # Chamada recursiva
    except exceptions.UserDeactivated:
        logger.error(f"Usuário [ID:{user_id}]: Conta desativada ou removida")
    except exceptions.TelegramAPIError:
        logger.exception(f"Usuário [ID:{user_id}]: Falha ao enviar")
    except exceptions.BotKicked:
        logger.exception(
            f"O bot foi removido do grupo. Removendo [ID:{user_id}] do banco de dados"
        )
        await repo.delete_customer(user_id)
    else:
        logger.info(f"Usuário [ID:{user_id}]: Enviado com sucesso")
