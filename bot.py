import asyncio
import random
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

# Токен бота
API_TOKEN ='8297894685:AAGKekyp4eZQ2ZF91sNrukTdLu8yyxPS0J0'

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# ========== КОМАНДА СТАРТ ==========
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "🎮 Добро пожаловать в игрового бота!\n\n"
        "Доступные игры:\n"
        "🎲 /dice - Бросить кубик\n"
        "🏀 /basketball - Баскетбольный мяч\n"
        "🎯 /darts - Дротики\n"
        "🎳 /bowling - Боулинг\n\n"
        "Или выберите игру:",
        reply_markup=main_menu()
    )

def main_menu():
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="🎲 Кубик", callback_data="game_dice"),
        InlineKeyboardButton(text="🏀 Баскетбол", callback_data="game_basketball")
    )
    builder.row(
        InlineKeyboardButton(text="🎯 Дротики", callback_data="game_darts"),
        InlineKeyboardButton(text="🎳 Боулинг", callback_data="game_bowling")
    )
    return builder.as_markup()

# ========== ОБРАБОТЧИКИ КНОПОК ==========
@dp.callback_query(F.data.startswith("game_"))
async def process_game_selection(callback: types.CallbackQuery):
    game = callback.data.split("_")[1]
    
    if game == "dice":
        await cmd_dice(callback.message)
    elif game == "basketball":
        await cmd_basketball(callback.message)
    elif game == "darts":
        await cmd_darts(callback.message)
    elif game == "bowling":
        await cmd_bowling(callback.message)
    
    await callback.answer()

# ========== ИГРА 1: КУБИК ==========
@dp.message(Command("dice"))
async def cmd_dice(message: types.Message):
    await message.answer_dice(emoji="🎲")

# ========== ИГРА 2: БАСКЕТБОЛ ==========
@dp.message(Command("basketball"))
async def cmd_basketball(message: types.Message):
    # Отправляем анимированный баскетбольный мяч
    dice = await message.answer_dice(emoji="🏀")
    
    # Ждем результат (Telegram присылает обновление)
    await asyncio.sleep(3)  # Ждем завершения анимации
    
    # Определяем результат по значению dice.dice.value
    # Значения: 1-2 - промах, 3-4 - попадание, 5 - попадание с отскоком
    value = dice.dice.value if hasattr(dice, 'dice') else random.randint(1, 5)
    
    if value in [1, 2]:
        result = "❌ Промах!"
    elif value in [3, 4]:
        result = "✅ Попадание!"
    else:  # value == 5
        result = "🎯 Попадание с отскоком от щита!"
    
    await message.reply(f"Результат броска: {result}")

# ========== ИГРА 3: ДРОТИКИ ==========
@dp.message(Command("darts"))
async def cmd_darts(message: types.Message):
    dice = await message.answer_dice(emoji="🎯")
    await asyncio.sleep(3)
    
    value = dice.dice.value if hasattr(dice, 'dice') else random.randint(1, 6)
    
    if value == 1:
        result = "🎯 В яблочко! 100 очков!"
    elif value == 2:
        result = "🔴 Красное кольцо! 50 очков!"
    elif value == 3:
        result = "🟢 Зеленое кольцо! 25 очков"
    elif value == 4:
        result = "⚪ Белое кольцо! 10 очков"
    elif value == 5:
        result = "⬛ Вне мишени! 1 очко"
    else:  # value == 6
        result = "💨 Мимо мишени! 0 очков"
    
    await message.reply(f"Результат броска: {result}\nВы набрали: {get_darts_score(value)} очков")

def get_darts_score(value):
    scores = {1: 100, 2: 50, 3: 25, 4: 10, 5: 1, 6: 0}
    return scores.get(value, 0)

# ========== ИГРА 4: БОУЛИНГ ==========
@dp.message(Command("bowling"))
async def cmd_bowling(message: types.Message):
    dice = await message.answer_dice(emoji="🎳")
    await asyncio.sleep(3)
    
    value = dice.dice.value if hasattr(dice, 'dice') else random.randint(1, 6)
    
    if value == 1:
        result = "💫 Страйк! Все кегли сбиты!"
        score = 10
    elif value == 6:
        result = "🌟 Страйк! Идеальный бросок!"
        score = 10
    elif value in [4, 5]:
        result = "🎳 Сбито несколько кеглей"
        score = random.randint(4, 9)
    else:
        result = "🎳 Всего пара кеглей"
        score = random.randint(1, 3)
    
    await message.reply(f"Результат броска: {result}\nОчки: {score}")

# ========== ОБРАБОТКА НЕИЗВЕСТНЫХ КОМАНД ==========
@dp.message()
async def unknown_command(message: types.Message):
    await message.reply(
        "Используйте команды:\n"
        "/start - начало работы\n"
        "/dice - бросить кубик\n"
        "/basketball - баскетбол\n"
        "/darts - дротики\n"
        "/bowling - боулинг",
        reply_markup=main_menu()
    )

# ========== ЗАПУСК БОТА ==========
async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())