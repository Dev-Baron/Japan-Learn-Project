from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

async def start_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text='💬 Добавить бота в чат!',
                    url='https://t.me/JapanWordsBot?startgroup=true&admin=post_messages+pin_messages+delete_messages+edit_messages'
                )
            ]
        ]
    )
    
async def help_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text='🏵 Администратор',
                    url='https://t.me/PlsCrack'
                )
            ]
        ]
    )