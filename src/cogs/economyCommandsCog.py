import json
import random
from discord import app_commands, User, Interaction, Embed
from discord.ext import commands
import os
import dotenv
import asyncio
from ..utility.profile_manager import *
from src.config.economy_config import(
    MAIN_CURRENCY,
    RARE_CURRENCY,
    XP_CURRENCY
)

# for now, currency name will be Study Token (main, easy-to-get, mostly used one), Sparks (rarer, more special) and braincells (XP - that helps people level up)
# Study tokens -> from daily tasks, completing their own tasks, being consistent
# Sparks -> from achievements, milestones, and being consistent in the long run rather than immediate; can be converted to Study tokens if needed
# braincells -> gained per completed tasks/milestone/study hour/minute

# database format
# user_id: {
#     "name": User's name,
#     "bio": User's bio,
#     "study_tokens": 0,
#     "gems": 0,
#     "braincells": 0,
# }

class economyCommandsCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.data_file = "src/data/user_data_economy.json"

    # * Commands start here
    @app_commands.command(name="create-profile", description="Create your profile to start earning currency")
    async def create_profile(self, interaction: Interaction, nickname: str = None, bio: str = None):
        # Check if the user already has a profile
        user_data = get_user_data(self.data_file, interaction.user.id)
        if user_data is not None:
            await interaction.response.send_message("You already have a profile!", ephemeral=True)
            return

        # Create the user's profile
        nickname = nickname if nickname else interaction.user.display_name
        bio = bio if bio else "This user hasn't set a bio yet."
        profile_created = create_user_profile(self.data_file, interaction.user.id, nickname, bio)
        if profile_created:
            await interaction.response.send_message(f"Profile created for {interaction.user.display_name}!", ephemeral=True)
        else:
            await interaction.response.send_message("Failed to create profile. Please try again later.", ephemeral=True)

    @app_commands.command(name="balance", description="Check your balance")
    async def balance(self, interaction: Interaction, user: User = None):
        if user is None:
            user = interaction.user

        user_data = get_user_data(self.data_file, user.id)
        # if user isn't in the database, prompt them to create a profile first
        if user_data is None:
            create_profile_prompt = create_profile_embed(user)
            await interaction.response.send_message(embed=create_profile_prompt, ephemeral=True)
            return

        balance_embed = Embed(title=f"{user_data['name']}'s Balance",
                              description=f"{MAIN_CURRENCY['icon']} {user_data.get('study_token', 0)} {MAIN_CURRENCY['abbr']}\n"
                              f"{RARE_CURRENCY['icon']} {user_data.get('gems', 0)} {RARE_CURRENCY['abbr']}\n"
                              f"{XP_CURRENCY['icon']} {user_data.get('braincells', 0)} {XP_CURRENCY['abbr']}",
                              color=0x6b1948)
        balance_embed.set_footer(text=f"You are currently at level {user_data['level']}.")
        balance_embed.set_thumbnail(url=user.avatar.url if user.avatar else user.default_avatar.url)

        await interaction.response.send_message(embed=balance_embed)



async def setup(bot):
    await bot.add_cog(economyCommandsCog(bot))