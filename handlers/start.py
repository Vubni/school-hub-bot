from json import load, dumps
from aiogram import Router, F
from aiogram.filters import CommandStart, Command, CommandObject
from aiogram.types import Message

import keyboards.inline_kbs as kb

from database.database import Database
import config
from aiogram.types import ReplyKeyboardRemove as KRemove
from html import escape
from FSM import fsm

from create_bot import bot

router = Router()

@router.message(CommandStart())
async def start(message: Message, command: CommandObject):
    command_args: str = command.args
    await (await message.answer("Удаление кнопки...", reply_markup=KRemove())).delete()
    user_id = message.from_user.id
    async with Database() as db:
        if command_args:
            if "connect_" in command_args:
                try:
                    token = command_args.replace("connect_", "")
                except:
                    return await message.answer("Некорректная ссылка подключения! Получите новую, перезапустив приложение!")
                res = await db.execute("SELECT user_id FROM tokens WHERE token=$1", (token,))
                if not res:
                    return await message.answer("Некорректная ссылка подключения! Получите новую, перезапустив приложение!")
                res = await db.execute("SELECT 1 FROM users WHERE telegram_id=$1", (user_id,))
                if res:
                    return await message.answer("Этот аккаунт уже подключён к другой учётной записи!")
                await db.execute("UPDATE users SET telegram_id=$2 WHERE id=$1", (res["user_id"], user_id))
                await message.answer("Я успешно подключён к учётной записи!🔥")
            
            res = await db.execute("SELECT id FROM users WHERE telegram_id=$1", (user_id,))
            if not res:
                return await message.answer("К сожалению вы ещё не подключили бота к аккаунту школьного помощника!")
            if "auth_" in command_args:
                try:
                    token = command_args.replace("auth_", "")
                except:
                    return await message.answer("Некорректная ссылка авторизации! Получите новую, перезапустив приложение!")
                await db.execute("INSERT INTO auth_tokens (token, user_id) VALUES ($1, $2)", (token, res["id"]))
                return await message.answer("Успешная авторизация! Вы можете вернуться в приложение.")
        else:
            res = await db.execute("SELECT id FROM users WHERE telegram_id=$1", (user_id,))
            if not res:
                return await message.answer("К сожалению вы ещё не подключили бота к аккаунту школьного помощника!")


    await message.answer("""<b>👋 Привет! Я помощник для школьного приложения!</b>

<b>📌 Что я умею:</b>
• Присылать расписание уроков
• Напоминать о мероприятиях
• Сообщать о сборах кружков
• Держать в курсе важных событий

<b>⚙️ Ты сам выбираешь, какие уведомления получать! Просто настрой меня под себя:</b>""", reply_markup=kb.main())
    
    
@router.message(Command("admin"))
async def start(message: Message, command: CommandObject):
    user_id = message.from_user.id
    async with Database() as db:
        res = await db.execute("SELECT 1 FROM admins_telegram WHERE user_id=$1", (user_id,))
        if not res:
            return
    await message.answer("Привет, администратор школьного приложения!", reply_markup=kb.admin_panel())