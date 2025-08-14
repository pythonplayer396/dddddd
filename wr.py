# bot.py
import discord
from discord.ext import commands

# Set your bot's prefix (e.g., !, ?, /)
bot = commands.Bot(command_prefix="!")

# Event: When the bot is ready
@bot.event
async def on_ready():
    print(f"Logged in as {bot.user.name} ({bot.user.id})")
    print("Bot is online!")

# Run the bot (replace 'YOUR_BOT_TOKEN' with your actual bot token)
bot.run("YOUR_BOT_TOKEN")
