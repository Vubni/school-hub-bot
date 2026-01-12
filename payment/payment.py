from core import time_now, strftime, strptime
from database.database import Database

import json

from aiogram.types import Message, PreCheckoutQuery
from aiogram import Router, F
from FSM import fsm
from config import logger
from datetime import datetime

router_payment = Router()


# @router_payment.pre_checkout_query(lambda query: True)
# async def pre_checkout_query_handler(pre_checkout_query: PreCheckoutQuery):
#     try:
#         await pre_checkout_query.answer(ok=True)
#     except Exception as e:
#         print(f"Ошибка в pre_checkout_query_handler: {e}")
#         await pre_checkout_query.answer(ok=False, error_message="Что-то пошло не так. Пожалуйста, попробуйте снова.")

            
# @router_payment.message(F.successful_payment)
# async def successful_payment(message: Message):