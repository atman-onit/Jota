import discord, os, dotenv
from dotenv import load_dotenv
from discord.ext import commands

load_dotenv()
TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()     
intents.message_content = True
intents.typing = False

class Bot(commands.Bot):

    async def setup_hook(self):
        await self.load_extension("cogs.general")
        await self.load_extension("cogs.greetings")
        await self.load_extension("cogs.moderation")
bot = Bot(command_prefix='!', intents=intents)


bot.run(TOKEN)
