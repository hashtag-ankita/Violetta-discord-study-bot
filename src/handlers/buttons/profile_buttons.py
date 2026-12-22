import discord
from discord import ui

from src.handlers.modals.bio_modal import BioModal
from src.handlers.modals.nickname_modal import NicknameModal

from src.utility.profile_manager import get_user_data


class ChangeBioButton(ui.Button):
    def __init__(self, user_id, data_file, disabled=False):
        super().__init__(
            label="Change Bio",
            emoji='📝',
            style=discord.ButtonStyle.primary,
            custom_id=f"profile:bio:{user_id}",
            disabled=disabled
        )

        self.user_id = user_id
        self.data_file = data_file

    async def callback(self, interaction: discord.Interaction):
        if interaction.user.id != self.user_id:
            await interaction.response.send_message(
                "You cannot edit someone else's profile!",
                ephemeral=True
            )
            return

        refresh_callback = self.view.refresh_callback
        
        await interaction.response.send_modal(
            BioModal(self.user_id, self.data_file, refresh_callback=refresh_callback)
        )


class ChangeNicknameButton(ui.Button):
    def __init__(self, user_id, data_file, disabled=False):
        super().__init__(
            label="Change Nickname",
            emoji="✏️",
            style=discord.ButtonStyle.secondary,
            custom_id=f"profile:nickname:{user_id}",
            disabled=disabled
        )

        self.user_id = user_id
        self.data_file = data_file

    async def callback(self, interaction: discord.Interaction):
        if interaction.user.id != self.user_id:
            await interaction.response.send_message(
                "You cannot edit someone else's profile!",
                ephemeral=True
            )
            return

        refresh_callback = self.view.refresh_callback

        await interaction.response.send_modal(
            NicknameModal(self.user_id, self.data_file, refresh_callback=refresh_callback)
        )


        