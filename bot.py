import discord, os, dotenv
from dotenv import load_dotenv
from discord.ext import commands

load_dotenv()
TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()     
intents.message_content = True
intents.typing = False

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.command()
async def puff(ctx):
    await ctx.send("puff puff pass")

@bot.command()
async def info(ctx):
    print(ctx.author)
    print(ctx.guild)
    print(ctx.channel)
    print(ctx.message)
    

bot.run(TOKEN)
