from aiogram import Dispatcher, Router, Bot, F
import asyncio
import logging

from src.handlers import router_main

token_my = "9153916299:AAFht56b95xF-qtzJRnVD2_Lty9VziqaPhA"

async def main():
    bot = Bot(token=token_my)
    dp = Dispatcher()
    dp.include_router(router=router_main)
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
