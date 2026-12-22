import discord
from discord import ui
from src.utility.profile_manager import update_user_field, get_user_data


class NicknameModal(ui.Modal, title="Change Your Nickname"):
    nickname = ui.TextInput(
        label="Your Profile Nickname",
        placeholder="What should we call you?",
        style=discord.TextStyle.short,
        max_length=32,
        required=True
    )

    def __init__(self, user_id, data_file, refresh_callback):
        super().__init__()

        self.user_id = user_id
        self.data_file = data_file
        self.refresh_callback = refresh_callback

    async def on_submit(self, interaction: discord.Interaction):
        if interaction.user.id != self.user_id:
            await interaction.response.send_message(
                "You cannot edit someone else's profile!",
                ephemeral=True
            )
            return

        new_nickname = self.nickname.value.strip()

        if not new_nickname:
            await interaction.response.send_message(
                "Your nickname cannot be empty!",
                ephemeral=True
            )
            return

        update_user_field(
            self.data_file,
            self.user_id,
            "name",
            new_nickname
        )

        await self.refresh_callback(self.user_id, self.data_file)

        await interaction.response.send_message(
            "Your profile nickname has been updated! ✨",
            ephemeral=True
        )
