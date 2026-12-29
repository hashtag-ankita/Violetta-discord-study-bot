from typing import Any

import discord
from discord import ui


class ConfirmButton(ui.Button):
    def __init__(self, user_id, confirm_callback):
        super().__init__(
            label="Confirm",
            style=discord.ButtonStyle.success,
            custom_id=f"confirm:action:{user_id}",
        )

        self.user_id = user_id
        self.confirm_callback = confirm_callback

    async def callback(self, interaction: discord.Interaction):
        # Permission check
        if interaction.user.id != self.user_id:
            await interaction.response.send_message(
                f"This is <@{self.user_id}>'s confirmation. You cannot click this.",
                ephemeral=True
            )
            return

        # Check whether already processed
        if self.view.processed:
            await interaction.response.send_message(
                "This action has already been processed!",
                ephemeral=True
            )
            return

        # Mark as processed BEFORE proceeding 
        self.view.mark_processed()

        await interaction.response.edit_message(
            view=self.view
        )

        await self.confirm_callback(interaction) 


class CancelButton(ui.Button):
    def __init__(self, user_id):
        super().__init__(
            label="Cancel",
            style=discord.ButtonStyle.danger,
            custom_id=f"cancel:action:{user_id}"
        )

        self.user_id = user_id

    async def callback(self, interaction: discord.Interaction):
        # Permission check
        if interaction.user.id != self.user_id:
            await interaction.response.send_message(
                f"This is <@{self.user_id}>'s confirmation. You cannot click this.",
                ephemeral=True
            )
            return

        # Check whether already processed
        if self.view.processed:
            await interaction.response.send_message(
                "This action has already been processed!",
                ephemeral=True
            )

        # Mark as processed BEFORE proceeding 
        self.view.mark_processed()

        await interaction.response.edit_message(
            view=self.view
        )

        await interaction.followup.send(
            "Action cancelled.",
            ephemeral=True
        )
