import os
import discord
from discord.ext import commands

TOKEN = os.getenv("TOKEN")
intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_member_join(member):
    ch = discord.utils.get(member.guild.text_channels, name="💬┊chat")
    if ch: await ch.send(f"👋 Welcome {member.mention} di DGW!")
    role = discord.utils.get(member.guild.roles, name="Member")
    if role: await member.add_roles(role)

@bot.command()
async def ticket(ctx):
    await ctx.send("🎫 Ticket DGW dibuka! Tulis masalah lu, admin bakal bantu!")

@bot.command()
async def roles(ctx):
    await ctx.send("🎭 SELECT ROLE DGW\n🎮 = Gamer\n🎵 = Music Lover")

@bot.event
async def on_ready():
    print(f"Bot {bot.user} ONLINE!")

bot.run(TOKEN)
