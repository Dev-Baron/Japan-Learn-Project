import asyncio
from config import Config
from aiogram import Bot, Dispatcher
from bot.database.db import db
from bot.handlers.user_handlers import router

bot = Bot(Config.BOT_TOKEN)
dp = Dispatcher()
    
async def main():
    await db.init_db()
    dp.include_router(router)
    await dp.start_polling(bot, skip_updates=True)

if __name__ == '__main__':
    asyncio.run(main())