import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# มีคะแนนเริ่มต้น 100 และเกิน 100 ได้
points = {}

def ensure_user(user_id):
    if user_id not in points:
        points[user_id] = 100

@bot.event
async def on_ready():
    print(f"Bot logged in as {bot.user}")

@bot.command()
async def คะแนน(ctx):
    ensure_user(ctx.author.id)
    await ctx.send(f"{ctx.author.name} มี `{points[ctx.author.id]}` คะแนน")

@bot.command()
async def เพิ่มคะแนน(ctx, amount: int):
    ensure_user(ctx.author.id)
    points[ctx.author.id] += amount
    await ctx.send(f"เพิ่ม {amount} คะแนน → ตอนนี้มี `{points[ctx.author.id]}` คะแนน")

@bot.command()
async def ลดคะแนน(ctx, amount: int):
    ensure_user(ctx.author.id)
    points[ctx.author.id] -= amount
    await ctx.send(f"ลด {amount} คะแนน → ตอนนี้เหลือ `{points[ctx.author.id]}` คะแนน")

@bot.command()
async def ประวัติคะแนน(ctx):
    ensure_user(ctx.author.id)
    await ctx.send(f"ประวัติคะแนนของ {ctx.author.name}: `{points[ctx.author.id]}` คะแนนทั้งหมด")

TOKEN = os.getenv("BOT_TOKEN")
bot.run(TOKEN)
