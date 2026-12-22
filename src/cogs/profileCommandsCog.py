import json
from discord import app_commands, User, Interaction
from discord.ext import commands
from src.utility.profile_manager import(
    get_user_data,
    create_profile_embed
)
from src.handlers.views.profile_view import ProfileView

# Will contain:
# /create-profile - create a profile for the user
# /profile - view your profile (or someone else's)
# /edit-profile - edit your profile (nickname, bio, etc.) - will be planned in future
# /delete-profile - delete your profile (and all associated data) - will be planned in future
# `update-bio` button - update your bio (or someone else's)
# `update-nickname` button - update your nickname (or someone else's)

class profileCommandsCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.data_file = "src/data/user_data_economy.json"

    @app_commands.command(name="profile", description="View your profile or someone else's")
    async def profile(self, interaction: Interaction, user: User = None):
        if user is None:
            user = interaction.user
        
        user_data = get_user_data(self.data_file, user.id)
        
        # if user isn't in the database, prompt them to create a profile first
        if user_data is None:
            create_profile_prompt = create_profile_embed(user)

            await interaction.response.send_message(
                embed=create_profile_prompt,
                ephemeral=True
            )
            return

        # Build the Components V2 profile
        profile_view = ProfileView(
            user=user,
            user_data=user_data,
            data_file=self.data_file,
            can_edit=(interaction.user.id == user.id)
        )

        await interaction.response.send_message(
            view=profile_view
        )

        profile_view.message = await interaction.original_response()


async def setup(bot):
    await bot.add_cog(profileCommandsCog(bot))