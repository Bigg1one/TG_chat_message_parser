from telethon import TelegramClient
import asyncio

# 🔑 Данные для входа (получаются на my.telegram.org)
api_id =    ""   # твой api_id
api_hash = ""
phone = ""   # номер твоего Telegram

# имя файла сессии
session_name = "tg_session"

async def dump_chat(chat_username, filename="telegram_chat.txt"):
    client = TelegramClient(session_name, api_id, api_hash)
    await client.start(phone=phone)

    messages = []
    async for message in client.iter_messages(chat_username, reverse=True):  # reverse=True → сначала старые
        text = message.text or ""
        sender = await message.get_sender()
        sender_name = sender.first_name if sender else "Unknown"
        messages.append(f"{sender_name}: {text}")

    with open(filename, "w", encoding="utf-8") as f:
        for line in messages:
            f.write(line + "\n")

    print(f"✅ История чата {chat_username} сохранена в {filename}")
    await client.disconnect()


if __name__ == "__main__":
    chat = ""   # сюда username чата, например @python
    asyncio.run(dump_chat(chat))
