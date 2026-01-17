from aiogram.types import Message


async def setting_groups(m: Message):
    await m.answer(text="""⚠️ Antes de começar a usar o bot, é necessário configurar os <b>grupos</b>.

Primeiro, crie 3 grupos que terão as seguintes funções:
1. 🛍 <b>Pedidos recebidos</b>
<i>Recebimento de novos pedidos, alteração de status e escolha de entregadores.</i>
2. 🚚 <b>Solicitações de novos entregadores</b>
<i>Recebimento e processamento de pedidos de cadastro de entregadores. Ponto de controle.</i>
3. 🎃 <b>Eventos</b>
<i>Responsável por todos os eventos que ocorrem no bot: criação de pedidos, novos cadastros, exclusão de perfil, alteração de dados pessoais etc.</i>

🤖 Após criar esses grupos, será necessário <b>me adicionar (@Dostavka30rus_bot) em cada um deles</b> e <b>conceder permissões de administrador</b>.

📝 Em seguida, para que eu saiba qual grupo serve para cada finalidade, <b>utilize em cada grupo o comando correspondente</b>:
● /set_orders_group
<i>Definir o grupo de pedidos recebidos</i>
● /set_couriers_group
<i>Definir o grupo de solicitações de novos entregadores</i>
● /set_events_group
<i>Definir o grupo de eventos</i>""")
