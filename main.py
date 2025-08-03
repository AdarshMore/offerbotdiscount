# # requirements.txt
# # ----------------
# # telethon==1.29.1
# # requests==2.31.0

# # Save this as main.py
# from telethon.sync import TelegramClient, events
# import re
# import requests
# import os

# # ============ USER SETTINGS ============
# API_ID = 28148951
# API_HASH = '02986518c2131e7154991b0aff5c145f'
# SOURCE_CHANNEL = 'official_offerbot'  # Source channel (can be public or private invite link)
# DEST_CHANNEL = '@discountforyou_deals'      # Your Telegram channel username
# BOT_TOKEN = '8481248380:AAE3zF11fTpmrPxV0M88z-V9riHxrGjUYf8'
# AFFILIATE_TAG = 'discountbot04-21'          # Your Amazon affiliate tag
# POSTED_LOG = 'posted_amazon.txt'
# # ========================================

# # Track already-posted links
# if not os.path.exists(POSTED_LOG):
#     open(POSTED_LOG, 'w').close()
# with open(POSTED_LOG, 'r') as f:
#     posted_links = set(f.read().splitlines())

# client = TelegramClient('session', API_ID, API_HASH)

# # ✅ Replace Amazon links with your affiliate tag
# def replace_amazon_links(text):
#     pattern = r"https://www\.amazon\.in/[^\s)]+"
#     matches = re.findall(pattern, text)
#     updated = False
#     affiliate_links = []

#     for url in matches:
#         if 'tag=' in url:
#             new_url = re.sub(r'tag=[^&\s]+', f'tag={AFFILIATE_TAG}', url)
#         else:
#             sep = '&' if '?' in url else '?'
#             new_url = url + f'{sep}tag={AFFILIATE_TAG}'
#         text = text.replace(url, new_url)
#         affiliate_links.append(new_url)
#         updated = True

#     return text, updated, affiliate_links

# # ✅ Post to your Telegram channel
# def post_to_channel(message, image_path=None):
#     if image_path and os.path.exists(image_path):
#         url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"
#         with open(image_path, 'rb') as img:
#             response = requests.post(url, data={
#                 'chat_id': DEST_CHANNEL,
#                 'caption': message,
#                 'parse_mode': 'HTML'
#             }, files={'photo': img})
#     else:
#         url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
#         response = requests.post(url, data={
#             'chat_id': DEST_CHANNEL,
#             'text': message,
#             'parse_mode': 'HTML',
#             'disable_web_page_preview': False
#         })

#     print("Posted to channel:", response.status_code)

# # ✅ Listen to new messages from source
# @client.on(events.NewMessage(chats=SOURCE_CHANNEL))
# async def handler(event):
#     raw = event.raw_text
#     image_path = None

#     # Download image if present
#     if event.message.media and event.message.photo:
#         try:
#             image_path = await event.download_media()
#         except:
#             pass

#     clean_text, updated, found_links = replace_amazon_links(raw)

#     if not updated:
#         print("⛔ No Amazon links found.")
#         return

#     for link in found_links:
#         if link in posted_links:
#             print("⚠️ Already posted:", link)
#             return

#     post_to_channel(clean_text, image_path)

#     with open(POSTED_LOG, 'a') as f:
#         f.write(found_links[0] + '\n')
#     posted_links.add(found_links[0])

# # ✅ Start the bot
# print("✅ Amazon Deals Bot is running...")
# client.start()
# client.run_until_disconnected()


# from telethon import TelegramClient, events
# import asyncio
# import os

# # ====== CONFIGURATION ======
# API_ID = 28148951
# API_HASH = '02986518c2131e7154991b0aff5c145f'
# SOURCE_BOT = 'official_offerbot'       # ✅ REAL source bot
# CONVERTER_BOT = 'ekconverter1bot'      # ✅ EarnKaro converter bot
# DEST_CHANNEL = 'discountforyou_deals'  # ✅ Your destination channel (no @)
# SESSION_NAME = 'ek_converter_forwarder'
# FORWARDED_LOG = 'forwarded_ids.txt'
# # ===========================

# if not os.path.exists(FORWARDED_LOG):
#     open(FORWARDED_LOG, 'w').close()
# with open(FORWARDED_LOG, 'r') as f:
#     forwarded_ids = set(f.read().splitlines())

# client = TelegramClient(SESSION_NAME, API_ID, API_HASH)


# @client.on(events.NewMessage(chats=SOURCE_BOT))
# async def handle_new_message(event):
#     message_id = str(event.message.id)

#     if message_id in forwarded_ids:
#         print("🔁 Already processed message.")
#         return

#     print("➡️ Forwarding to EK Converter Bot...")
#     async with client.conversation(CONVERTER_BOT, timeout=30) as conv:
#         await conv.send_message(event.message)
#         try:
#             response = await conv.get_response()
#             await client.send_message(DEST_CHANNEL, response)
#             print("✅ Forwarded to destination channel.")

#             with open(FORWARDED_LOG, 'a') as log_file:
#                 log_file.write(message_id + '\n')
#             forwarded_ids.add(message_id)

#         except asyncio.TimeoutError:
#             print("❌ Timed out waiting for converter bot reply.")


# print("✅ Bot is running and listening for new messages from @official_offerbot...")
# client.start()
# client.run_until_disconnected()

from telethon import TelegramClient, events
import re
import asyncio
import os

# ================ USER CONFIG =================
API_ID = 28148951
API_HASH = '02986518c2131e7154991b0aff5c145f'
SOURCE_CHANNEL = 'offerbot_india'
DEST_CHANNEL = 'discountforyou_deals'
EK_BOT = 'ekconverter1bot'
AMAZON_TAG = 'discountbot04-21'
POSTED_LOG = 'posted.txt'
# ==============================================

client = TelegramClient('session', API_ID, API_HASH)

if not os.path.exists(POSTED_LOG):
    open(POSTED_LOG, 'w').close()
with open(POSTED_LOG, 'r') as f:
    posted = set(f.read().splitlines())

# ===== AMAZON UTIL =====
def has_amazon_link(text):
    return re.search(r'https?://(?:www\.)?amazon\.in/[^\s)]+', text)

def convert_amazon_links(text):
    """Adds or replaces Amazon affiliate tag."""
    pattern = r'https?://(?:www\.)?amazon\.in/[^\s)]+'
    matches = re.findall(pattern, text)
    for url in matches:
        if 'tag=' in url:
            new_url = re.sub(r'tag=[^&\s]+', f'tag={AMAZON_TAG}', url)
        else:
            sep = '&' if '?' in url else '?'
            new_url = url + f'{sep}tag={AMAZON_TAG}'
        text = text.replace(url, new_url)
    return text

# ===== MAIN POSTING FUNCTION =====
async def send_to_channel(text, image_path=None):
    if image_path:
        await client.send_file(DEST_CHANNEL, image_path, caption=text)
    else:
        await client.send_message(DEST_CHANNEL, text)

# ===== AMAZON FLOW =====
async def handle_amazon_post(event):
    print("🟡 Amazon post detected.")
    text = convert_amazon_links(event.message.text or "")
    media_path = None

    if event.message.media:
        media_path = await client.download_media(event.message.media)

    post_key = text.strip()[:100]
    if post_key in posted:
        print("🔁 Already posted.")
        return

    await send_to_channel(text, media_path)

    with open(POSTED_LOG, 'a') as f:
        f.write(post_key + '\n')
    posted.add(post_key)

    if media_path and os.path.exists(media_path):
        os.remove(media_path)

# ===== EARNKARO BOT FLOW =====
async def handle_other_post(event):
    print("➡️ Forwarding message to EK bot...")
    media_path = None

    try:
        async with client.conversation(EK_BOT, timeout=25) as conv:
            await conv.send_message(event.message)
            response = await conv.get_response()

        ek_text = response.text or event.message.text

        if response.media:
            media_path = await client.download_media(response.media)
        elif event.message.media:
            media_path = await client.download_media(event.message.media)

        post_key = ek_text.strip()[:100]
        if post_key in posted:
            print("🔁 Already posted.")
            return

        await send_to_channel(ek_text, media_path)

        with open(POSTED_LOG, 'a') as f:
            f.write(post_key + '\n')
        posted.add(post_key)

    except Exception as e:
        print("❌ EK bot error:", e)
    finally:
        if media_path and os.path.exists(media_path):
            os.remove(media_path)

# ===== TELEGRAM EVENT HANDLER =====
@client.on(events.NewMessage(chats=SOURCE_CHANNEL))
async def handler(event):
    print("📩 New message received.")
    try:
        text = event.message.text or ""
        if has_amazon_link(text):
            await handle_amazon_post(event)
        else:
            await handle_other_post(event)
    except Exception as e:
        print("❌ Handler error:", e)

# ===== START BOT =====
print("✅ Bot is running...")
client.start()
client.run_until_disconnected()
