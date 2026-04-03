from pyrogram import Client, filters
from pyrogram.types import ChatPermissions
import time

API_ID = 31324011
API_HASH = "623f9e58f29b17e3123b9696b886e78f"
BOT_TOKEN = "8761829811:AAHqm0xyq13C2OQnzre9CC_th1Od5HWI8Hw"

app = Client("PowerGroupBot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

START_PIC = "https://ibb.co/7xwfsLG9.jpg"

warnings_db = {}
gban_list = set()
gmute_list = set()
antilink_settings = {}
notes_db = {}
filters_db = {}

def style_box(title, body):
    return f'''
┏━━━━━━━━━━━━━━━━━━━━━━━┓
┃  ✦ {title} ✦
┣━━━━━━━━━━━━━━━━━━━━━━━┫
┃  {body}
┗━━━━━━━━━━━━━━━━━━━━━━━┛

『 ᴅᴇᴠᴇʟᴏᴘᴇʀ : 𝐒𝐈𝐆𝐌𝐀 🍷 』
'''

def is_admin(member):
    return member.status in ("administrator", "creator")

async def check_admin(message):
    member = await message.chat.get_member(message.from_user.id)
    if not is_admin(member):
        await message.reply(style_box("ACCESS DENIED","❌ Admin only"))
        return False
    return True

@app.on_message(filters.command("start"))
async def start(client, message):
    await message.reply_photo(START_PIC, caption=style_box("WELCOME","⚡ Bot Ready
🔥 Full Power Active"))

@app.on_message(filters.command("help"))
async def help_cmd(client, message):
    await message.reply(style_box("HELP MENU",
    "/ban /unban /kick
/mute /unmute /gmute /gban
/promote /demote
/pin /unpin
/lock /unlock
/warn /warnings /clearwarns
/antilink on/off
/save /get
/filter /stop
/id /info /ping /tagall /alive"))

@app.on_message(filters.new_chat_members)
async def welcome(client, message):
    for user in message.new_chat_members:
        await message.reply(style_box("WELCOME", f"👋 {user.mention}
Enjoy stay"))

@app.on_message(filters.command("ban"))
async def ban(client, message):
    if not await check_admin(message): return
    if not message.reply_to_message: return
    user = message.reply_to_message.from_user
    await message.chat.ban_member(user.id)
    await message.reply(style_box("BANNED", user.mention))

@app.on_message(filters.command("unban"))
async def unban(client, message):
    if not await check_admin(message): return
    if not message.reply_to_message: return
    user = message.reply_to_message.from_user
    await message.chat.unban_member(user.id)
    await message.reply(style_box("UNBANNED", user.mention))

@app.on_message(filters.command("kick"))
async def kick(client, message):
    if not await check_admin(message): return
    if not message.reply_to_message: return
    user = message.reply_to_message.from_user
    await message.chat.ban_member(user.id)
    await message.chat.unban_member(user.id)
    await message.reply(style_box("KICKED", user.mention))

@app.on_message(filters.command("mute"))
async def mute(client, message):
    if not await check_admin(message): return
    if not message.reply_to_message: return
    user = message.reply_to_message.from_user
    await message.chat.restrict_member(user.id, ChatPermissions())
    await message.reply(style_box("MUTED", user.mention))

@app.on_message(filters.command("unmute"))
async def unmute(client, message):
    if not await check_admin(message): return
    if not message.reply_to_message: return
    user = message.reply_to_message.from_user
    await message.chat.restrict_member(user.id, ChatPermissions(can_send_messages=True))
    await message.reply(style_box("UNMUTED", user.mention))

@app.on_message(filters.command("gmute"))
async def gmute(client, message):
    if not await check_admin(message): return
    if not message.reply_to_message: return
    user = message.reply_to_message.from_user
    gmute_list.add(user.id)
    await message.reply(style_box("GMUTE", user.mention))

@app.on_message(filters.command("gban"))
async def gban(client, message):
    if not await check_admin(message): return
    if not message.reply_to_message: return
    user = message.reply_to_message.from_user
    gban_list.add(user.id)
    await message.reply(style_box("GBAN", user.mention))

@app.on_message(filters.command("pin"))
async def pin(client, message):
    if not await check_admin(message): return
    if not message.reply_to_message: return
    await message.reply_to_message.pin()
    await message.reply(style_box("PIN", "📌 Message pinned"))

@app.on_message(filters.command("unpin"))
async def unpin(client, message):
    if not await check_admin(message): return
    await message.chat.unpin_all_messages()
    await message.reply(style_box("UNPIN", "📍 Unpinned"))

@app.on_message(filters.command("lock"))
async def lock(client, message):
    if not await check_admin(message): return
    await message.chat.set_permissions(ChatPermissions())
    await message.reply(style_box("LOCKED", "🔒 Group locked"))

@app.on_message(filters.command("unlock"))
async def unlock(client, message):
    if not await check_admin(message): return
    await message.chat.set_permissions(ChatPermissions(can_send_messages=True))
    await message.reply(style_box("UNLOCK", "🔓 Group unlocked"))

@app.on_message(filters.command("warn"))
async def warn(client, message):
    if not await check_admin(message): return
    if not message.reply_to_message: return
    user = message.reply_to_message.from_user
    warnings_db[user.id] = warnings_db.get(user.id, 0) + 1
    count = warnings_db[user.id]
    if count >= 3:
        await message.chat.ban_member(user.id)
        warnings_db[user.id] = 0
        await message.reply(style_box("AUTO BAN", user.mention))
    else:
        await message.reply(style_box("WARN", f"{user.mention} ({count}/3)"))

@app.on_message(filters.command("warnings"))
async def warnings(client, message):
    if not message.reply_to_message: return
    user = message.reply_to_message.from_user
    count = warnings_db.get(user.id, 0)
    await message.reply(style_box("WARNINGS", f"{user.mention}: {count}"))

@app.on_message(filters.command("clearwarns"))
async def clearwarns(client, message):
    if not await check_admin(message): return
    if not message.reply_to_message: return
    user = message.reply_to_message.from_user
    warnings_db[user.id] = 0
    await message.reply(style_box("CLEARED", user.mention))

@app.on_message(filters.command("antilink"))
async def antilink(client, message):
    if not await check_admin(message): return
    chat_id = message.chat.id
    antilink_settings[chat_id] = "on" in message.text
    await message.reply(style_box("ANTILINK", f"{'ON' if antilink_settings[chat_id] else 'OFF'}"))

@app.on_message(filters.command("save"))
async def save_note(client, message):
    if not await check_admin(message): return
    try:
        _, key, text = message.text.split(" ", 2)
        notes_db[key] = text
        await message.reply(style_box("SAVED", key))
    except:
        await message.reply("Usage: /save key text")

@app.on_message(filters.command("get"))
async def get_note(client, message):
    try:
        key = message.text.split(" ")[1]
        await message.reply(style_box("NOTE", notes_db.get(key, "Not found")))
    except:
        await message.reply("Usage: /get key")

@app.on_message(filters.command("filter"))
async def add_filter(client, message):
    if not await check_admin(message): return
    try:
        _, word, reply = message.text.split(" ", 2)
        filters_db[word] = reply
        await message.reply(style_box("FILTER ADDED", word))
    except:
        await message.reply("Usage: /filter word reply")

@app.on_message(filters.command("stop"))
async def stop_filter(client, message):
    if not await check_admin(message): return
    word = message.text.split(" ")[1]
    filters_db.pop(word, None)
    await message.reply(style_box("FILTER REMOVED", word))

@app.on_message(filters.command("info"))
async def info(client, message):
    user = message.from_user
    await message.reply(style_box("INFO", f"👤 {user.first_name}
🆔 {user.id}"))

@app.on_message(filters.command("id"))
async def get_id(client, message):
    await message.reply(style_box("ID", f"User: {message.from_user.id}
Chat: {message.chat.id}"))

@app.on_message(filters.command("ping"))
async def ping(client, message):
    start = time.time()
    m = await message.reply("Pinging...")
    end = time.time()
    await m.edit(style_box("PING", f"{round((end-start)*1000)} ms"))

@app.on_message(filters.command("tagall"))
async def tagall(client, message):
    if not await check_admin(message): return
    members = []
    async for m in app.get_chat_members(message.chat.id):
        members.append(m.user.mention)
    await message.reply(style_box("TAG ALL", " ".join(members[:50])))

@app.on_message(filters.text)
async def watcher(client, message):
    if message.from_user:
        if message.from_user.id in gban_list or message.from_user.id in gmute_list:
            await message.delete()
        if antilink_settings.get(message.chat.id) and ("http" in message.text or "t.me" in message.text):
            await message.delete()
        for word, reply in filters_db.items():
            if word.lower() in message.text.lower():
                await message.reply(reply)

@app.on_message(filters.command("alive"))
async def alive(client, message):
    await message.reply(style_box("BOT STATUS", "🤖 Bot alive
⚡ Running
🔥 Full power"))

app.run()
