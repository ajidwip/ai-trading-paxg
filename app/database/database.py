import aiosqlite
from app.config.settings import DATABASE


async def get_connection():
    return await aiosqlite.connect(DATABASE)