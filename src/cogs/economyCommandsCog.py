import json
from discord import app_commands, User, Interaction
from discord.ext import commands

from src.utility.profile_manager import(
    get_user_data,
    create_profile_embed
)

from src.config.economy_config import(
    MAIN_CURRENCY,
    RARE_CURRENCY,
    XP_CURRENCY
)

from src.handlers.views.balance_view import BalanceView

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

        # Build the components V2 balance
        balance_view = BalanceView(
            user=user,
            user_data=user_data,
            data_file=self.data_file,
            can_edit=(interaction.user.id == user.id)
        )

        await interaction.response.send_message(
            view=balance_view
        )


async def setup(bot):
    await bot.add_cog(economyCommandsCog(bot))