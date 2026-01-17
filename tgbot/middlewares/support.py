from aiogram import types, Dispatcher
from aiogram.dispatcher.handler import CancelHandler
from aiogram.dispatcher.middlewares import BaseMiddleware


# Criaremos um middleware no qual todo o processamento das mensagens
# para usuários e operadores que estão em atendimento será feito aqui.
# A partir daqui, as mensagens nem sequer serão encaminhadas para os handlers.
class SupportMiddleware(BaseMiddleware):
    def __init__(self, Dispatcher: Dispatcher):
        super().__init__()
        self.dp = Dispatcher

    async def on_pre_process_message(self, message: types.Message, data: dict):
        # Primeiro, vamos obter o estado atual do usuário,
        # pois o state: FSMContext não chega até aqui
        state = self.dp.current_state(chat=message.from_user.id, user=message.from_user.id)

        # Obtemos o valor do estado em formato de string e comparamos
        state_str = str(await state.get_state())
        if state_str == "in_support":
            # Pegamos o ID do segundo usuário e enviamos a mensagem para ele
            data = await state.get_data()
            second_id = data.get("second_id")
            await message.copy_to(second_id)

            # Impedimos que a mensagem continue para os handlers
            raise CancelHandler()
