import discord
from discord import ui

from src.handlers.views.profile_view import ProfileView
from src.utility.profile_manager import get_user_data


class ViewProfileButton(ui.Button):
    def __init__(self, user, data_file):
        super().__init__(
            label="View Profile",
            style=discord.ButtonStyle.secondary,
            custom_id=f"balance:profile:{user.id}"
        )

        self.user = user
        self.user_id = user.id
        self.data_file = data_file
        self.user_data = get_user_data(file_path=self.data_file, user_id=self.user_id)

    async def callback(self, interaction: discord.Interaction):
        profile_view = ProfileView(
            user=self.user,
            data_file=self.data_file,
            user_data=self.user_data,
            can_edit=(interaction.user.id == self.user_id)
        )

        await interaction.response.send_message(
            view=profile_view
        )