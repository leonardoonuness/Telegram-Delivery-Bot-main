from typing import List


class Repo:
    """Camada de abstração do banco de dados"""

    def __init__(self, conn):
        self.conn = conn

    # promocodes
    async def add_promo(self, promo_name: str, promo_usages: int, promo_code: str = None):
        """
        Registro de código promocional
        @param promo_name: Nome simbólico do código promocional
        @param promo_usages: Quantidade de usos do código
        @param promo_code: Conjunto único de caracteres (se não informado, será gerado)
        """
        await self.conn.execute(f"""
INSERT INTO promocodes (promo_name, promo_usages, promo_code) VALUES (\'{promo_name}\', {promo_usages}, \'{promo_code}\'""")

    async def edit_promo(self, promo_code: str, column: str, data: str):
        """
        Edição de código promocional
        @param promo_code: Conjunto único de caracteres
        @param column: Coluna a ser editada
        @param data: Novos dados
        """
        await self.conn.execute("""
UPDATE promocodes SET {0} = \'{1}\' WHERE promo_code = \'{2}\'""".format(column, data, promo_code))

    async def delete_promo(self, promo_code: str):
        """
        Exclusão de código promocional
        @param promo_code: Conjunto único de caracteres
        """
        await self.conn.execute(f"""
DELETE FROM promocodes WHERE promo_code = \'{promo_code}\'""")

    # partners
    async def add_partner(self, userid: int, city: str):
        """
        Adicionar parceiro
        @param userid: Identificador único do Telegram
        @param city: Cidade do parceiro
        """
        await self.conn.execute("""
INSERT INTO partners (city, userid) VALUES (\'{0}\', {1})""".format(city, userid))

    async def change_partner_status(self, partner_userid: int, status: bool):
        """
        Alterar status do parceiro
        @param partner_userid: Identificador único do Telegram
        @param status: Status a ser definido
        """
        if status is True:
            await self.conn.execute(
                """UPDATE partners SET working = True WHERE userid = {0}""".format(partner_userid))
        else:
            await self.conn.execute(
                """UPDATE partners SET working = False WHERE userid = {0}""".format(partner_userid))

    async def set_group_id(self, group_type: str, group_id: int, city: str):
        """
        Definir ID do grupo
        @param group_type: Tipo do grupo
        @param group_id: Identificador único do Telegram
        @param city: Cidade do parceiro
        """
        await self.conn.execute("""
UPDATE partners SET {0} = {1} WHERE city = \'{2}\'""".format(group_type, group_id, city)
                                )

    async def is_partner_exists(self, city: str = None, userid=None):
        """
        Verificar se o parceiro existe
        @param city: Cidade do parceiro
        @param userid: Identificador único do Telegram
        """
        if city is None:
            result = await self.conn.fetchval(
                "SELECT EXISTS("
                "SELECT 1 "
                "FROM partners "
                "WHERE userid='{0}')".format(userid)
            )
        else:
            result = await self.conn.fetchval(
                "SELECT EXISTS("
                "SELECT 1 "
                "FROM partners "
                "WHERE city='{0}')".format(city)
            )
        return result

    async def get_partner(self, city: str = None, userid: int = None):
        """
        Obter dados do parceiro
        @param city: Cidade do parceiro
        @param userid: Identificador único do Telegram
        """
        if city is None:
            result = await self.conn.fetchrow("""
SELECT * FROM partners WHERE userid = \'{0}\'""".format(userid))
        else:
            result = await self.conn.fetchrow("""
SELECT * FROM partners WHERE city = \'{0}\'""".format(city))
        return result

    async def get_partners(self, with_main: bool = False):
        """
        Obter todos os parceiros
        @param with_main: Incluir administrador?
        """
        execute_request = "SELECT * FROM partners"
        if with_main is False:
            execute_request += " WHERE main = False"
        execute_request += " ORDER BY city"
        rows = await self.conn.fetch(execute_request)
        return rows

    async def get_available_cities(self):
        """
        Obter cidades disponíveis (ativas)
        """
        result = await self.conn.fetch(
            """SELECT * FROM partners WHERE working = True ORDER BY city"""
        )
        return result

    async def delete_partner(self, city: str = None, userid: int = None):
        """
        Remover parceiro
        @param city: Cidade do parceiro
        @param userid: Identificador único do Telegram
        """
        if city is None:
            await self.conn.execute("""
DELETE FROM partners WHERE userid = {0}""".format(userid))
        else:
            await self.conn.execute("""
            DELETE FROM partners WHERE city = \'{0}\'""".format(city))

    # managers
    async def add_manager(self, userid: int, name: str, city: str, number: str):
        """
        Adicionar gerente
        @param userid: Identificador único do Telegram
        @param name: Nome completo do gerente
        @param city: Cidade do gerente
        @param number: Telefone do gerente
        """
        await self.conn.execute("""
INSERT INTO managers (userid, city, name, number)
VALUES ({0}, \'{1}\', \'{2}\', \'{3}\')""".format(userid, city, name, number))

    async def get_manager(self, userid):
        """
        Obter dados do gerente
        """
        result = await self.conn.fetchrow("""
SELECT * FROM managers WHERE userid={0}""".format(userid))
        return result

    async def is_manager_exists(self, userid):
        """
        Verificar se o gerente existe
        """
        result = await self.conn.fetchval("""
SELECT EXISTS(
SELECT 1
FROM managers
WHERE userid={0})
""".format(userid))
        return result
