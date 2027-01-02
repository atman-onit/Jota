import discord 
from discord.ext import commands

class greetings(commands.Cog): #class general extends commands.cog
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member):
        channel = member.guild.system_channel
        if channel is not None:
            await channel.send(f'Welcome to the Guild{member.mention}.')
    
    @commands.Cog.listener()
    async def on_member_remove(self, member):
        channel = member.guild.system_channel
        if channel is not None:
            await channel.send(f'Bye-bye {member.mention}.')

    @commands.Cog.listener()
    async def on_member_ban(guild, member):
        channel = guild.system_channel
        if channel is not None:
                await channel.send(f'{member.mention} banned from the Guild. Feed them to sandworm!')

    

async def setup(bot): #takes in bot and
    await bot.add_cog(greetings(bot)) #adds cog (class with methods(commands) grouped) to the bot
     