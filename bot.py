import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
  print(f"Bot aktif! {bot.user} olarak giriş yaptı.")


@bot.command()
async def merhaba(ctx):
  await ctx.send("Selam! Mobil üzerinden botum çalışıyor.")


# Token'ını tırnak işaretleri arasına yapıştır
bot.run("6d3eddf75aecebf7bff36372c1ce4126d82511a4454ecee29a17cecb8359758e")
