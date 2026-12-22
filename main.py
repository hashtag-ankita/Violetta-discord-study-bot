import discord
from discord import Client, app_commands
from discord.ext import commands, tasks
import time
import os
import dotenv
from asyncio import *
import random

class Client(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix=commands.when_mentioned_or("v!"), intents=discord.Intents.all())

        self.cogsList = ["src.cogs.economyCommandsCog", "src.cogs.profileCommandsCog"]
        self.status_messages = [
            {"type": discord.ActivityType.playing, "message": "status 1"},
            {"type": discord.ActivityType.watching, "message": "status 2"},
            {"type": discord.ActivityType.listening, "message": "status 3"},
            {"type": discord.ActivityType.competing, "message": "status 4"}
        ]

        self.status_types = [
            discord.Status.online,
            discord.Status.idle,
            discord.Status.dnd
        ]
        self.current_status_index = 0
        self.current_type_index = 0

    async def setup_hook(self):
        if self.cogsList:
            for ext in self.cogsList:
                await self.load_extension(ext)

    @tasks.loop(seconds=120)
    async def change_status(self):
        status = random.choice(self.status_messages)
        activity = discord.Activity(type=status["type"], name=status["message"])
        status_type = random.choice(self.status_types)
        await self.change_presence(activity=activity, status=status_type)

    async def on_ready(self):
        print(f"Logged in as {self.user.name}")
        try:
            synced = await self.tree.sync()
            print(f"Synced {len(synced)} commands")
        except Exception as e:
            print(f"Error syncing commands: {e}")
        if not self.change_status.is_running():
            self.change_status.start()
        print("--------------------------------")

dotenv.load_dotenv()

client = Client()
client.run(os.getenv("BOT_TOKEN"))
