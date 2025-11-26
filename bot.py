import logging
from aiogram import Bot, Dispatcher, executor, types

API_TOKEN = "ТОКЕН_СЮДА"   # вставь свой новый токен

CHANNEL_ID = "@Abuzik1wn"  # твой канал
PROMO_LINK = "https://t.me/Abuzik1wn/12"  # твой промо-пост

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start_cmd(message: types.Message):
    user = message.from_user.id
    try:
        member = await bot.get_chat_member(CHANNEL_ID, user)
        if member.status in ['member', 'creator', 'administrator']:
            await message.answer(
                "🔥 Ты подписан! Лови своё промо:",
                reply_markup=types.InlineKeyboardMarkup().add(
                    types.InlineKeyboardButton("Получить промо", url=PROMO_LINK)
                )
            )
        else:
            raise Exception
    except:
        await message.answer(
            "Чтобы получить промо — подпишись на канал 👇",
            reply_markup=types.InlineKeyboardMarkup().add(
                types.InlineKeyboardButton("Подписаться", url="https://t.me/Abuzik1wn")
            )
        )

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
