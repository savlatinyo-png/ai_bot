import os
from asyncio import run
from aiohttp import web
from aiogram import Bot, Dispatcher
from handlers import router

dp = Dispatcher()
bot = Bot("9188794218:AAGCoaVp3tBOQNt1dIE4Fxo5BkV7S8ZAT4U")

async def health_check(request):
    return web.Response(text="Bot ishlayapti!")

async def start_web_server():
    app = web.Application()
    app.router.add_get("/", health_check)
    runner = web.AppRunner(app)
    await runner.setup()
    
    port = int(os.environ.get("PORT", 8080))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()

async def start():
    dp.include_router(router)
    await start_web_server()
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

run(start())
