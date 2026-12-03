from aiogram import Dispatcher, Router, Bot, F
from aiogram.filters import Command
from aiogram.types import Message

import asyncio
import logging

token_my = "9153916299:AAFht56b95xF-qtzJRnVD2_Lty9VziqaPhA"

router_main = Router()


@router_main.message(Command("start"))
async def start_handler(message: Message):
    await message.answer("hello")

@router_main.message(Command("about"))
async def abot_handler(message: Message):
    await message.answer("Привет меня зовут kukurma, я твой персональный тг-бот, в последующем у меня будут свои функции)")

@router_main.message(F.text == "пока")
async def parting(message: Message):
    await message.answer("До скорых встреч!!!")

async def main():
    bot = Bot(token=token_my)
    dp = Dispatcher()
    dp.include_router(router=router_main)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
