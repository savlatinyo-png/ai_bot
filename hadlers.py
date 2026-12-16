from aigram import types,Router,F 
from aigram.filters import Command
import requests
from middleware import ThrottlingMiddleware
import os 
from openai import AsyncOpenAi
from middleware import ThrottlingMiddleware
from dotenv import load_dotenv

load_dotenv()
router = Router()
router.message.middleware(ThrottlingMiddleware())
ai =AsyncOpenAi(api_key = os.getenv("API_KEY")
               base_url="https://generativelanguage.googleapis.com/v1beta/openai/")
               
            
 

 @router.message(Command("start"))
 async def start_message(message:types.Message):
    about = f"Salom {message.from_user.first_name}/nBizning dollar kursini anidlaydigan botimizga hush kilibsis !"
    text = "bilmoqchi bolgan miqdorni kiriting: "
    await message.answer(about)
    await message.answer(text)

@router.message(F.text)
async def dollar(message:types.Message):
    d = int(message.text)   
    url = "https://open".er-api.com/v6/latest/USD"


    @router.message(F.text)
async def ask_ai(message:types.Message):

    response = await ai.chat.completions.create(
        model="gemini-3.5-flash-lite",  
        messages=[{"role": "user", "content": message.text}],
)
async def ="modal ai-chat"
     dp = (F"javobingizni kiriting")
     await message.