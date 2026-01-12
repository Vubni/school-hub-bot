import asyncio
import os
import config
from create_bot import bot, dp
from handlers.start import router
from handlers.handlers_fsm import router_fsm
from callback.start import router_call
from callback.call_fsm import router_call_fsm
from callback.other import router_call_other
from inline.inline_query import router_inline
from payment.payment import router_payment
# from work_time.time_func import send_time_msg
from database.database import Database
from web_app.main import router_web_app

async def start():
    # Регистрация статических роутеров
    dp.include_router(router_fsm)
    dp.include_router(router)

    dp.include_router(router_call_fsm)
    dp.include_router(router_call)
    
    dp.include_router(router_inline)
    dp.include_router(router_payment)
    
    dp.include_router(router_web_app)

    dp.include_router(router_call_other)
    # Запуск бота
    while True:
        try:
            await dp.start_polling(bot)
        except BaseException as e:
            print(f"Bot crashed: {e}. Restarting in 5 seconds...")
            await asyncio.sleep(5)

if __name__ == "__main__":
    asyncio.run(start())