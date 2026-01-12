from json import load, dumps
from aiogram import Router, F
from aiogram.types import Message

import keyboards.inline_kbs as kb
import keyboards.reply_kbs as reply_kb

from database.database import Database
import config, pytz, json
from aiogram.types import ReplyKeyboardRemove as KRemove
from FSM import fsm

from datetime import datetime

from aiogram.types import InlineKeyboardMarkup as IMarkup
from aiogram.types import InlineKeyboardButton as IButton
from create_bot import bot


router_fsm = Router()

@router_fsm.message(fsm.News.events)  # Убрали фильтр F.text
async def attention_edit_news(message: Message):
    user_id = message.from_user.id
    
    if message.text:
        # Пользователь отправил текст
        await fsm.set_data({"text": message.text}, user_id)
        await message.answer(
            "Теперь отправьте дату мероприятия или нажмите кнопку 'Сегодняшняя дата'.",
            reply_markup=reply_kb.news_add_date()
        )
        await fsm.register_next(fsm.News.events_2, user_id)
        
    elif message.photo:
        # Пользователь отправил фото
        photo_file_id = message.photo[-1].file_id
        
        # Получаем текущие данные из машины состояний
        current_data = await fsm.get_data(user_id)
        current_data["photo"] = photo_file_id  # Добавляем file_id фото в данные
        current_data["text"] = message.text
        
        await fsm.set_data(current_data, user_id)
        await message.answer(
            "Фото принято! Теперь отправьте дату мероприятия или нажмите кнопку 'Сегодняшняя дата'.",
            reply_markup=reply_kb.news_add_date()
        )
        await fsm.register_next(fsm.News.events_2, user_id)
        
    else:
        await message.answer("Пожалуйста, отправьте текстовое описание или фото мероприятия.")