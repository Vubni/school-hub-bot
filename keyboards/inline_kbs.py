from aiogram.types import WebAppInfo
from aiogram.types import InlineKeyboardMarkup as IMarkup
from aiogram.types import InlineKeyboardButton as IButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
import config
from aiogram.types import KeyboardButton as KButton
from aiogram.types import ReplyKeyboardMarkup as RMarkup
from aiogram.types import KeyboardButtonRequestUser as KUser
from aiogram.types import KeyboardButtonRequestChat as KChat

def main():
    inline_kb_list = [[IButton(text="Уведомления", callback_data="notification")]]
    return IMarkup(inline_keyboard=inline_kb_list)

def admin_panel():
    inline_kb_list = [
        [IButton(text="Расписание", callback_data="admin_schedule"), IButton(text="Новости", callback_data="admin_news")],
        [IButton(text="Рассылка", callback_data="admin_broadcast")]]
    return IMarkup(inline_keyboard=inline_kb_list)

def admin_news():
    inline_kb_list = [
        [IButton(text="Добавить мероприятие", callback_data="admin_news_events"), IButton(text="Добавить достижение", callback_data="admin_news_achievements")],
        [IButton(text="Добавить олимпиаду", callback_data="admin_news_olimpiads")],
        [IButton(text="Назад", callback_data="admin")]]
    return IMarkup(inline_keyboard=inline_kb_list)

def back(callback_data="start"):
    inline_kb_list = [[IButton(text="Назад", callback_data=callback_data)]]
    return IMarkup(inline_keyboard=inline_kb_list)