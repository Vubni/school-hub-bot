from aiogram import Router, F

import keyboards.inline_kbs as kb
import keyboards.reply_kbs as reply_kb

from database.database import Database
from aiogram.types import ReplyKeyboardRemove as KRemove
from aiogram.types import CallbackQuery
from FSM import fsm

from datetime import datetime
import pytz

from create_bot import moscow_tz
from core import time_passed_since

import config

from aiogram.types import FSInputFile, InputMediaPhoto

router_call = Router()

@router_call.callback_query(F.data.in_(['start', 'settings']))
async def menu(call: CallbackQuery):
    message = call.message
    await (await message.answer("Удаление кнопки...", reply_markup=KRemove())).delete()
    await message.edit_text(config.TEXT_MAIN, reply_markup=kb.new())
    

@router_call.callback_query(F.data == 'test')
async def test(call: CallbackQuery):
    await call.answer("В разработке 🛠️", True)


@router_call.callback_query(F.data == 'admin')
async def admin(call: CallbackQuery):
    message = call.message
    await message.edit_text("Привет, администратор школьного приложения!", reply_markup=kb.admin_panel())


@router_call.callback_query(F.data == 'admin_news')
async def admin_news(call: CallbackQuery):
    message = call.message
    user_id = call.from_user.id
    await fsm.delete_register(user_id)
    await message.edit_text("Управление новостями:", reply_markup=kb.admin_news())
    
@router_call.callback_query(F.data == 'admin_news_events')
async def admin_news_events(call: CallbackQuery):
    message = call.message
    user_id = call.from_user.id
    await fsm.register_next(fsm.News.events, user_id)
    await message.edit_text("Отправьте мне информацию о мероприятии с фото в следующем формате:\n\n"
                            "<b>Название</b>\n<i>Описание</i>\nссылка=Ссылка на источник(необязательно)\n\n", 
                            reply_markup=kb.back("admin_news"))
    await message.answer("Пример:")
    await message.answer_photo(photo=FSInputFile("data/example_event.png"), caption="Концерт ко Дню знаний\nПриглашаем всех на концерт, посвящённый Дню знаний! Вас ждут выступления талантливых учеников, музыкальные номера и много сюрпризов. Не пропустите это яркое событие!\nссылка=https://example.com/event")