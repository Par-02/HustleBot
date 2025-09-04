import discord
from discord.ext import commands
import asyncio
import config

# Initialize Bot
bot = commands.Bot(command_prefix=config.PREFIX, intents=discord.Intents.all())

# Load Cogs (Commands)
extensions = ["cogs.weekly_goals", "cogs.daily_goals"]

async def load_extensions():
    for ext in extensions:
        await bot.load_extension(ext)

async def main():
    await load_extensions()
    await bot.start(config.TOKEN)

# Run the bot
asyncio.run(main())
