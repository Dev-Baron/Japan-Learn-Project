from aiogram import Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

from bot.database.db import db

from bot.keyboards.user_kb import start_keyboard, help_keyboard
from bot.states.user_states import GameStates
from bot.utils.phrase import random_phrase
from bot.utils.word import random_word

router = Router()

@router.message(Command('start'))
async def cmd_start(message: types.Message):
    
    keyboard = await start_keyboard()
    await message.reply(
        text='🌸 <b>Конничи ва!</b> Добро пожаловать в <b>Japan Words Bot</b> — твоего карманного учителя японского языка! 🇯🇵\n\n'
            '<b>Здесь ты будешь учить язык на реальных примерах, а не скучных таблицах:</b>\n\n'
            '<blockquote>• 📖 Получай <b>случайные предложения</b> с переводом'
            '\n• 🔊 Слушай произношение (скоро)' 
            '\n• 🧠 Учись через контекст — как носители!'
            '\n• 🎯 Подходит для всех уровней: до <b>JLPT N1</b></blockquote>'
            '\n\n<b><i>✨ Начни прямо сейчас — отправь /help</i></b>',
        parse_mode='HTML',
        reply_markup=keyboard
    )

@router.message(Command('help'))
async def help(message: types.Message):
    
    keyboard = await help_keyboard()
    await message.reply(
        text='''
<b>Привет! Вот что я умею:

/start — приветственное сообщение  
/help — показать эту справку

/word — Случайное слово
/random — Случайная фраза

✨ Все предложения взяты из открытого проекта Tatoeba — это реальные фразы, которые используют носители!

💡 Совет: читай предложения вслух, чтобы тренировать произношение и интонацию.

Скоро появится:
• Аудио с произношением  
• Японский словарь с переводом на русский
• Режим состязаний с рейтинговыми очками

Если хочешь поддержать разработку — просто пользуйся ботом и делись им с друзьями! 🇯🇵</b>''',
        parse_mode='HTML',
        reply_markup=keyboard
    )

@router.message(Command('random'))
async def phrase(message: types.Message):
    pair = await random_phrase()
    await message.reply(f"🇷🇺 {pair['rus']}\n🇯🇵 {pair['jpn']}")

@router.message(Command('word'))
async def JapanWord(message: types.Message):
    pair = await random_word()
    await message.reply(f"🇷🇺 {pair['rus']}\n🇯🇵 {pair['jpn']}")
    
@router.message(Command('game'))
async def gaming(message: types.Message, state: FSMContext):
    pair = await random_word()
    RUSword = pair['rus']
    JPNword = pair['jpn']
    
    await state.update_data(
        correct_answer=JPNword,
        russian_word=RUSword,
        attempts=3
    )

    await message.reply(f'<b>📟 {message.from_user.full_name} начал игру. Ваша задача перевести слово <i>{RUSword}</i> на японский:</b>\n\n<b>ℹ️ Чтобы дать ответ, просто напишите его.</b>', 'HTML')
    await state.set_state(GameStates.waiting_for_word)
    
@router.message(GameStates.waiting_for_word)
async def check_answer(message: types.Message, state: FSMContext):
    data = await state.get_data()
    correct_answer = data.get('correct_answer')
    attempts = data.get('attempts', 3)
    user_answer = message.text.strip()
    
    if user_answer.lower() == correct_answer.lower():
        await message.reply(f'💪 <b>Поздравляю с победой <i>{message.from_user.first_name}</i>! Ответ был {correct_answer}. На ваш поинт-счет было зачислено 2 очка.</b>', 'HTML')
        await db.add_points(message.from_user.id, 2)
        await state.clear()
        return
    
    else:
        attempts -= 1
        if attempts > 0:
            await state.update_data(attempts=attempts)
            await message.reply(f'<b>❄️ | Неправильно. Осталось попыток: {attempts}. Попробуй еще раз!</b>', 'HTML')
        else:
            await message.reply(
                '<b>💊 | Ваши попытки закончились :[\nСыграйте еще одну игру...</b>',
                parse_mode='HTML'
            )
            await state.clear()
            return

@router.message(Command('profile'))
async def user_profile(message: types.Message):
    user_id = message.from_user.id
    user_data = await db.get_user(user_id)
    
    if not user_data:
        full_name = message.from_user.full_name
        await db.add_user(user_id=int(user_id), full_name=str(full_name))
        user_data = await db.get_user(user_id)
    
    progress = await db.get_progress(int(user_id))
    profile_text = f"""<b>
🏝 Профиль {message.from_user.full_name}
    
⚜️ Основные данные:
├ Юзер-ID: {user_data["user_id"]}
└ Полное имя: {user_data["full_name"]}
    
🏤 Учебные данные:
├ Завершено заданий: {progress["passed"]}
├ Количество очков: {progress["points"]}
└ Дней в STRIKE: {progress["strike"]}
</b>"""
    
    await message.reply(
        text=profile_text,
        parse_mode='HTML'
    )

@router.message(Command('top'))
async def show_leaderboard(message: types.Message):
    top_users = await db.get_leaderboard(limit=10)
    
    if not top_users:
        await message.reply("🏆 Таблица лидеров пока пуста!")
        return

    leaderboard_text = "<b>🏆 ТОП-10 игроков по поинтам: </b>\n\n"
    for i, user in enumerate(top_users, start=1):
        name = user["name"] or "Аноним"
        points = user["points"]
        leaderboard_text += f"{i}. {name} — {points} очк.\n"

    await message.reply(leaderboard_text, parse_mode="HTML")