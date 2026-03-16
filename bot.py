import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message

from config import BOT_TOKEN, ARTIST_CONTACT

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

user_data = {}

illustration_prices = {
    "Полнорост": 4000,
    "Халф": 3500,
    "Портрет": 2000
}

background_prices = {
    "Простой": 0,
    "Фотобаш": 0,
    "Рисованный": 1000
}


@dp.message(F.text == "/start")
async def start(message: Message):
    await message.answer(
        "Привет! Я бот для расчёта стоимости заказа.\n\n"
        "Напиши /calc чтобы начать расчёт.\n"
        "Напиши /contact чтобы связаться с художником."
    )


@dp.message(F.text == "/contact")
async def contact(message: Message):
    await message.answer(f"Напишите мне для заказа: {ARTIST_CONTACT}")


@dp.message(F.text == "/calc")
async def calc_start(message: Message):
    user_data[message.from_user.id] = {}
    await message.answer(
        "Выбери тип иллюстрации:\n"
        "Полнорост\n"
        "Халф\n"
        "Портрет"
    )


@dp.message(F.text.in_(["Полнорост", "Халф", "Портрет"]))
async def choose_type(message: Message):
    user_id = message.from_user.id
    user_data.setdefault(user_id, {})
    user_data[user_id]["type"] = message.text

    await message.answer(
        "Теперь выбери фон:\n"
        "Простой\n"
        "Фотобаш\n"
        "Рисованный"
    )


@dp.message(F.text.in_(["Простой", "Фотобаш", "Рисованный"]))
async def choose_background(message: Message):
    user_id = message.from_user.id
    user_data.setdefault(user_id, {})
    user_data[user_id]["background"] = message.text

    await message.answer(
        "Теперь напиши количество персонажей цифрой:\n"
        "1\n2\n3\n4"
    )


@dp.message(F.text.in_(["1", "2", "3", "4"]))
async def choose_characters(message: Message):
    user_id = message.from_user.id
    user_data.setdefault(user_id, {})

    if "type" not in user_data[user_id] or "background" not in user_data[user_id]:
        await message.answer("Сначала напиши /calc")
        return

    characters = int(message.text)
    art_type = user_data[user_id]["type"]
    background = user_data[user_id]["background"]

    base_price = illustration_prices[art_type]
    bg_price = background_prices[background]
    extra_price = (characters - 1) * (base_price * 0.5)
    total = int(base_price + bg_price + extra_price)

    await message.answer(
        f"Ваш заказ:\n"
        f"Тип: {art_type} — {base_price}\n"
        f"Фон: {background} — {bg_price}\n"
        f"Персонажей: {characters}\n"
        f"Доплата: {int(extra_price)}\n\n"
        f"Итог: {total}\n\n"
        f"Для заказа: {ARTIST_CONTACT}"
    )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())