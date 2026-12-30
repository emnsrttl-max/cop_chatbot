import discord
from discord.ext import commands
import random
import os
import requests

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

# Zararli olanlar listesi
zararlilar = ["deodorant",
                "odakokusu",
                 "parfüm",
                   "sprey"]

# Zararli olmayanlar listesi (istersen ekleyebilirsin)
zararsizlar = ["su",
                "sabun",
                  "krem"]

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giris yaptik')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def nasilsin(ctx):
    await ctx.send("Ben bir sohbet botuyum. Duygularim yok size nasil yardimci olabilirim?")

@bot.command()
async def mem(ctx):
    img_name = random.choice(os.listdir('images'))
    with open(f'images/{img_name}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

def get_duck_image_url():
    url = 'https://random.dog/woof.json'
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.command('duck')
async def duck(ctx):
    image_url = get_duck_image_url()
    await ctx.send(image_url)

# Kullanimi: $sor deodorant   veya   $sor oda kokusu
@bot.command()
async def sor(ctx, *, urun):
    urun = urun.lower()

    for i in zararlilar:
        if i in urun:
            await ctx.send(f"{i} zararli.")
            return

    for i in zararsizlar:
        if i in urun:
            await ctx.send(f"{i} zararli degil.")
            return

    await ctx.send("Bu urun listemde yok.")

bot.run("token")
