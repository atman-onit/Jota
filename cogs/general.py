import discord 
from discord.ext import commands

class general(commands.Cog): #class general extends commands.cog
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def puff(self, ctx):
        await ctx.send("puff puff pass")

    @commands.command()
    async def serverinfo(self, ctx):
        await ctx.send(f"Guild : {ctx.guild.name}\nDuke : {ctx.guild.owner.mention}\n {ctx.guild.description}")

    @commands.command()
    async def userinfo(self, ctx, member :  discord.Member):
        await ctx.send(f'{member.display_name}, alias: {member.name}\nJoined at {member.joined_at} with badges {member.roles}')

async def setup(bot): #takes in bot and
    await bot.add_cog(general(bot)) #adds cog (class with methods(commands) grouped) to the bot
    