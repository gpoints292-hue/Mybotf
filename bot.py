import asyncio
import random
import threading
import os
from flask import Flask
from telethon import TelegramClient
from telethon.sessions import StringSession

# --- بياناتك جاهزة بالكامل ---
API_ID = 39551128
API_HASH = 'f10ac0ae64e6fc5dbd1a257f2ad8ddda'
SESSION_STRING = '1BJWap1wBu6XrxDH95J9tz67v_3Q0a8QruveADxGMos9SMxY3nsY52x9-OfT41sy1sFKyadqeKr0Y-pu8cEONgLBgldZg7C1CtaxTk6ev6gdjLcAkueNREyvl7p1gU-O1M3sc-NbmI9Q7OKDMNkG-4RIZzmACSEEPamq2nY-siZ7Nw74Gqfu6LZqOsVILHIeqEqROBOcW-SVu5T1KmxOxVs-Mffq8PpNEA01S8hWXgROjuIrcfdbK0MmeJ6dC9C2kAjTam3QZe8UetAnwHq4XbBGTUm3yYU2vFSJDUa50czB7_9__cfVAAdLnGYGF-qJiYB7LWkuNsj4HpxxkwjnYVkbY1lPL0Q8='
BOT_USERNAME = '@PlayQuestsGoogleBot'
# ----------------------------

# سيرفر صغير لإبقاء البوت شغالاً على Render
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running 24/7!"

def run_web():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

client = TelegramClient(StringSession(SESSION_STRING), API_ID, API_HASH)

async def click_button(bot, text_part):
    messages = await client.get_messages(bot, limit=1)
    if messages and messages[0].buttons:
        for row in messages[0].buttons:
            for button in row:
                if text_part in button.text:
                    await button.click()
                    return True
    return False

async def main():
    await client.start()
    print("✅ البوت اشتغل بنجاح على السحابة!")
    
    numbers_pool = list(range(290, 301))
    random.shuffle(numbers_pool)

    while True:
        try:
            if not numbers_pool:
                numbers_pool = list(range(290, 301))
                random.shuffle(numbers_pool)
            
            chosen_number = numbers_pool.pop()

            # 1. الضغط على "رجوع للبطولة"
            await click_button(BOT_USERNAME, "رجوع للبطولة")
            await asyncio.sleep(3)

            # 2. الضغط على اسم اللعبة "Gossip Harbor"
            await click_button(BOT_USERNAME, "Gossip Harbor")
            await asyncio.sleep(3)

            # 3. الضغط على الإيميل التحتاني
            await click_button(BOT_USERNAME, "dj***e@gmail.com")
            await asyncio.sleep(3)

            # 4. الضغط على "إدخال عدد النقاط"
            await click_button(BOT_USERNAME, "إدخال عدد النقاط")
            await asyncio.sleep(3)

            # 5. إرسال الرقم المختار
            await client.send_message(BOT_USERNAME, str(chosen_number))
            print(f"🚀 تم إرسال الرقم: {chosen_number}")

            # الانتظار 3 دقائق و 5 ثواني
            await asyncio.sleep(185)

        except Exception as e:
            print(f"⚠️ صار خطأ بسيط: {e}، رح أرجع أحاول بعد دقيقة")
            await asyncio.sleep(60)

if __name__ == '__main__':
    threading.Thread(target=run_web, daemon=True).start()
    with client:
        client.loop.run_until_complete(main())
