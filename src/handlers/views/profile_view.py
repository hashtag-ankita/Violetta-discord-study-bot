import discord
from discord import ui
from src.config.economy_config import(
    MAIN_CURRENCY,
    RARE_CURRENCY,
    XP_CURRENCY
)

from src.handlers.buttons.profile_buttons import (
    ChangeBioButton,
    ChangeNicknameButton
)

from src.utility.profile_manager import get_user_data

# PROFILE_BANNER_URL = "https://cdn.discordapp.com/attachments/1430293207648043030/1483010857389785170/Untitled_design.gif?ex=6b0f263d&is=6b0dd4bd&hm=fccebbcc3cec277ed62462e5205487adf2f99c405db3cc1a7db0bc8d7e00ab9f&"


class ProfileView(ui.LayoutView):
    def __init__(self, user, user_data, data_file, can_edit=True):
        super().__init__(timeout=180)

        self.user = user

        container = ui.Container(
            accent_colour=discord.Colour(0x6b1948),
        )

        # Profile heading and avatar
        container.add_item(
            ui.Section(
                ui.TextDisplay(
                    f"# {user.name}'s Profile\n"
                    f"**Nickname:** {user_data['name']}\n"
                    f"**Level:** {user_data['level']}"
                ),
                accessory=ui.Thumbnail(
                    user.display_avatar.url
                )
            )
        )

        # container.add_item(ui.Separator())

        # # Decorative banner
        # banner = ui.MediaGallery()
        # banner.add_item(media=PROFILE_BANNER_URL)

        # container.add_item(banner)

        container.add_item(ui.Separator())

        # About section
        container.add_item(
            ui.TextDisplay(
                f"**Bio:** {user_data['bio']}\n"
            )
        )

        container.add_item(ui.Separator())

        # Economy section
        container.add_item(
            ui.TextDisplay(
                "**Wallet**\n"
                f"{MAIN_CURRENCY['icon']} {user_data.get('study_tokens', 0):,} {MAIN_CURRENCY['abbr']}\n"
                f"{RARE_CURRENCY['icon']} {user_data.get('gems', 0):,} {RARE_CURRENCY['abbr']}\n"
                f"{XP_CURRENCY['icon']} {user_data.get('braincells', 0):,} {XP_CURRENCY['abbr']}"
            )
        )

        container.add_item(ui.Separator())

        # Profile Editing Buttons (if the user can edit)
        container.add_item(
            ui.ActionRow(
                ChangeBioButton(
                    user.id, data_file, disabled=not can_edit
                ),
                ChangeNicknameButton(
                    user.id, data_file, disabled=not can_edit
                )
            )
        )

        self.add_item(container)


    # ? check if this works for refreshing the profile embed
    async def refresh_callback(self, user_id, data_file):
        upd_user_data = get_user_data(file_path=data_file, user_id=user_id)

        # * Construct a new ProfileView using updated_data
        new_view = ProfileView(
            user=self.user,
            user_data=upd_user_data,
            data_file=data_file,
            can_edit=True
        )

        # * make sure the new view also knows the original message
        new_view.message = self.message

        # * edit the original message to display the new view
        await self.message.edit(view=new_view)