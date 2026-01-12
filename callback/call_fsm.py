from json import load, dumps
from aiogram import Router, F
from aiogram.filters import CommandStart, Command, CommandObject
from aiogram.types import Message

import keyboards.inline_kbs as kb

from database.database import Database
import config
from aiogram.types import ReplyKeyboardRemove as KRemove
from aiogram.types import CallbackQuery, LabeledPrice

from aiogram.types import InlineKeyboardMarkup as IMarkup
from aiogram.types import InlineKeyboardButton as IButton
from aiogram.filters import StateFilter

from FSM import fsm

from create_bot import bot

router_call_fsm = Router()

@router_call_fsm.callback_query(F.data == 'use_promo_code', StateFilter(fsm.Oplata.promo_0, fsm.Oplata.version))
async def use_promo_code(call: CallbackQuery):
    message = call.message
    user_id = call.from_user.id
    await message.edit_text("<b>Пожалуйста, <b>отправьте промокод</b>, который хотите применить или <b>продолжайте без него.</b></b>", reply_markup=kb.back("0_oplata"))
    await fsm.register_next(fsm.Oplata.promo, user_id)