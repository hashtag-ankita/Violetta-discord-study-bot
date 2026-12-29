import discord
from discord import ui

from src.handlers.buttons.confirmation_buttons import (
    ConfirmButton,
    CancelButton
)

from src.utility.profile_manager import get_user_data

class ConfirmationView(ui.LayoutView):
    def __init__(self, user, confirmation_message, confirm_callback, recipient = None):
        super().__init__(timeout=180)

        self.user = user # the sender's id
        if recipient:
            self.recipient = recipient # recipient's id, if any
        # ? confirmation_message => either dict or tuple -- first try, as dict {title="", content=""}
        self.message_title = confirmation_message['title']
        self.message_content = confirmation_message['content']

        self.confirm_callback = confirm_callback

        self.processed = False

        container = ui.Container(
            accent_colour=discord.Colour(0x6b1948),
        )

        container.add_item(
            ui.TextDisplay(
                f"### {self.message_title.capitalize()}\n"
                f"{self.message_content.capitalize()}"
            )
        )

        container.add_item(ui.Separator())

        container.add_item(
            ui.ActionRow(
                ConfirmButton(
                    user.id,
                    confirm_callback=confirm_callback
                ),
                CancelButton(
                    user.id
                )
            )
        )

        self.add_item(container)


    def disable_buttons(self):
        # Disabling every button
        for item in self.walk_children():
            if isinstance(item, ui.Button):
                item.disabled = True

    def mark_processed(self):
        self.processed = True
        self.disable_buttons()