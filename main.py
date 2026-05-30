import discord
from discord.ext import commands, tasks
import requests

DISCORD_TOKEN = "MET_TON_TOKEN_DISCORD"
GAMEFLIP_API_KEY = "MET_TA_CLE_API"
CHANNEL_ID = 1234567890  # remplace par ton salon Discord ID

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

seen = set()

def get_sales():
    headers = {"Authorization": f"Bearer {GAMEFLIP_API_KEY}"}
    url = "https://gameflip.com/api/v1/sales"

    try:
        r = requests.get(url, headers=headers)
        if r.status_code != 200:
            return []
        return r.json()
    except:
        return []

@tasks.loop(minutes=1)
async def loop():
    channel = bot.get_channel(CHANNEL_ID)
    sales = get_sales()

    for s in sales:
        sid = str(s.get("id"))

        if sid in seen:
            continue

        seen.add(sid)

        item = s.get("title", "Unknown")
        price = s.get("price", 0)

        await channel.send(
            f"🛒 Nouvelle vente\n"
            f"Item: {item}\n"
            f"Prix: {price}$"
        )

@bot.event
async def on_ready():
    print("Bot OK")
    loop.start()

bot.run(DISCORD_TOKEN)
