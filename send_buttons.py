import asyncio
import os
from telegram import Bot, InlineKeyboardButton, InlineKeyboardMarkup

# --- CONFIGURAZIONE DA SECRETS ---
TOKEN = os.environ['TELEGRAM_BOT_TOKEN']
CHAT_ID = os.environ['TELEGRAM_CHAT_ID']  # Es. @NomeDelTuoGruppo

# --- BOTTONI INLINE ---
keyboard = [
    [InlineKeyboardButton("Volpe Giocosa", url='https://t.me/volpegiocosa')],
    [InlineKeyboardButton("Eventi Board Game", url='https://t.me/eventibg')]
]

markup = InlineKeyboardMarkup(keyboard)

# --- FUNZIONE ASINCRONA ---
async def main():
    bot = Bot(token=TOKEN)
    message = await bot.send_message(chat_id=CHAT_ID, text="🎯 Clicca sui nostri canali:", reply_markup=markup)
    print(f"Messaggio inviato! ID: {message.message_id}")

# --- ESECUZIONE ---
asyncio.run(main())
