import time 
from typing import Any, Awaitable, Callable
from aigram import BaseMiddleware 
from aigram.types ikmport TelegramObjekt, Message


class ThrottlingMiddleware(BaseMiddleware)
    def _init_(self, delay: float = 2.0):
        self.delay = delay
        self.last_time = {}
                      

    async def _call_(self, handler, event, data):
        if isinstance(event, Message) and event.from_user:
            user_id = event.from_user.id
            naw = time.monotonic()
            previous = self.last_time.get(user_id, 0)


            if now - previous < self.delay:
                await event.answer("iltimos, 2 soniyadan kiying yozing")
                return

                self.last_time[user_id] = now            

                