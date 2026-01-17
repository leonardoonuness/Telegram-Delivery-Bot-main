from aiogram import types
from aiogram.filters import Filter

# -----------------------------
# Filtro de Roles
# -----------------------------
class RoleFilter(Filter):
    key = "role"

    def __init__(self, role: str):
        self.role = role

    async def __call__(self, message: types.Message) -> bool:
        user_role = getattr(message.from_user, "role", None)
        return user_role == self.role


# -----------------------------
# Filtro de Admin
# -----------------------------
class AdminFilter(Filter):
    async def __call__(self, message: types.Message) -> bool:
        admin_ids = [123456789, 987654321]  # substitua pelos IDs reais
        return message.from_user.id in admin_ids
