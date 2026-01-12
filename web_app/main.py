from aiogram import Router, F
from aiogram.types import Message, WebAppData
from aiogram.filters import Command
import json
import logging
from database.database import Database
from aiogram.types import ReplyKeyboardRemove as KRemove
import keyboards.inline_kbs as kb


router_web_app = Router()

# @router_web_app.message(F.web_app_data)
# async def handle_webapp_data(message: Message): 
#     web_app_data = message.web_app_data