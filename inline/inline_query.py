from core import *
import config
from json import dumps

from aiogram.types import (
    InlineQuery,
    InlineQueryResultPhoto,
    InlineQueryResultVideo,
    InlineQueryResultVoice,
    InputTextMessageContent,
    InlineQueryResultArticle,
    InlineQueryResultDocument,
    InlineQueryResultsButton,
    WebAppInfo
)

from aiogram.types import InlineKeyboardMarkup as IMarkup
from aiogram.types import InlineKeyboardButton as IButton
from aiogram import Router, F
from database.database import Database

router_inline = Router()

# @router_inline.inline_query()
# async def inline_handler(inline_query: InlineQuery):
#     user_id = inline_query.from_user.id
#     results = []