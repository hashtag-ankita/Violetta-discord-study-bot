import discord
from discord import ui
from src.utility.profile_manager import update_user_field, get_user_data


class BioModal(ui.Modal, title="Change Your Bio"):
    bio = ui.TextInput(
        label="About Me",
        placeholder="Tell us a little about yourself...",
        style=discord.TextStyle.paragraph,
        max_length=200,
        required=False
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

        new_bio = self.bio.value.strip()

        update_user_field(
            self.data_file,
            self.user_id,
            "bio",
            new_bio
        )

        await self.refresh_callback(self.user_id, self.data_file)

        await interaction.response.send_message(
            "Your bio has been updated successfully! ✨",
            ephemeral=True
        )
