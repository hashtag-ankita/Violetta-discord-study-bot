import json
import random
from discord import app_commands, User, Interaction, Embed
from discord.ext import commands
import os
import dotenv
import asyncio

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

class economyCommandCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.data_file = "src/data/user_data_economy.json"
        self.main_currency = "Study Token"
        self.main_currency_abbr = "ST"
        self.main_currency_icon = "<:study_token_icon:1577081296910286900>"

        self.rare_currency = "Gems"
        self.rare_currency_abbr = "GP"
        self.rare_currency_icon = "💎"

        self.xp_currency = "Braincells"
        self.xp_currency_abbr = "BrC"
        self.xp_currency_icon = "🧠"

    def load_data(self):
        if not os.path.exists(self.data_file):
            with open(self.data_file, "w") as f:
                json.dump({}, f)
            return {}
        else:
            with open(self.data_file, "r") as f:
                return json.load(f)

    def save_data(self, data):
        with open(self.data_file, "w") as f:
            json.dump(data, f, indent=4)

    # ! Keep a look at this
    def get_user_data(self, user_id):
        data = self.load_data()
        user_id_str = str(user_id)
        if user_id_str not in data:
            # If the user doesn't exist in the database, return None
            return None
        return data[user_id_str]

    # * Commands start here
    @app_commands.command(name="create-profile", description="Create your profile to start earning currency")
    async def create_profile(self, interaction: Interaction, nickname: str = None, bio: str = None):
        user_id_str = str(interaction.user.id)
        data = self.load_data()

        if user_id_str in data:
            await interaction.response.send_message("You already have a profile!")
            return

        # Set default values if nickname or bio is not provided
        if nickname is None:
            nickname = interaction.user.name
        if bio is None:
            bio = "This user hasn't set a bio yet."

        # Create the user's profile
        data[user_id_str] = {
            "name": nickname,
            "bio": bio,
            "study_tokens": 0,
            "gems": 0,
            "braincells": 0,
            "level": 0
        }

        self.save_data(data)
        await interaction.response.send_message(f"Profile created for {nickname}!", ephemeral=True)

    @app_commands.command(name="balance", description="Check your balance")
    async def balance(self, interaction: Interaction, user: User = None):
        if user is None:
            user = interaction.user

        user_data = self.get_user_data(user.id)
        # if user isn't in the database, prompt them to create a profile first
        if user_data is None:
            create_profile_embed = Embed(description=f"{user.display_name} doesn't have a profile yet. Please create one using `/create-profile`")
            await interaction.response.send_message(embed=create_profile_embed, ephemeral=True)
            return

        balance_embed = Embed(title=f"{user_data['name']}'s Balance",
                              description=f"{self.main_currency_icon} {user_data['study_tokens']} {self.main_currency_abbr}\n"
                              f"{self.rare_currency_icon} {user_data['gems']} {self.rare_currency_abbr}\n"
                              f"{self.xp_currency_icon} {user_data['braincells']} {self.xp_currency_abbr}",
                              color=0x00ff00)
        balance_embed.set_footer(text=f"You are currently at level {user_data['level']}.")
        balance_embed.set_thumbnail(url=user.avatar.url if user.avatar else user.default_avatar.url)
        balance_embed.set_image(url="https://cdn.discordapp.com/attachments/1430293207648043030/1483010857389785170/Untitled_design.gif?ex=6b0f263d&is=6b0dd4bd&hm=fccebbcc3cec277ed62462e5205487adf2f99c405db3cc1a7db0bc8d7e00ab9f&")

        await interaction.response.send_message(embed=balance_embed)


async def setup(bot):
    await bot.add_cog(economyCommandCog(bot))