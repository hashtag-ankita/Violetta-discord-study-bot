import discord
from discord import ui
from src.config.economy_config import(
    MAIN_CURRENCY,
    RARE_CURRENCY,
    XP_CURRENCY
)

from src.handlers.buttons.balance_buttons import (
    ViewProfileButton
)

from src.utility.profile_manager import get_user_data


class BalanceView(ui.LayoutView):
    def __init__(self, user, user_data, data_file, can_edit=True):
        super().__init__(timeout=180)

        container = ui.Container(
            accent_color=discord.Colour(0x6b1948),
        )

        # Balance heading (no avatar)
        if can_edit:
            container.add_item(
                ui.Section(
                    ui.TextDisplay(
                        f"### Your Wallet\n"
                        f"## {user_data.get('study_token', 0)} {MAIN_CURRENCY['abbr']}\n"
                        f"-# {MAIN_CURRENCY['name']}"
                    ),
                    # View your profile button
                    accessory=ViewProfileButton(
                            user=user,
                            data_file=data_file,
                        )
                )
            )
        else:
            container.add_item(
                ui.Section(
                    ui.TextDisplay(
                        f"### {user.name}'s Wallet\n"
                        f"## {user_data.get('study_token', 0)} {MAIN_CURRENCY['abbr']}\n"
                        f"-# {MAIN_CURRENCY['name']} {MAIN_CURRENCY['icon']}"
                    ),
                    # View profile button
                    accessory=ViewProfileButton(
                        user=user,
                        data_file=data_file
                    )
                )
            )

        container.add_item(ui.Separator())

        # Display other currencies and current xp (braincells)
        container.add_item(
            ui.TextDisplay(
                f"{RARE_CURRENCY['icon']} {user_data.get('gems', 0)} {RARE_CURRENCY['abbr']}\n"
                f"{XP_CURRENCY['icon']} {user_data.get('braincells', 0)} {XP_CURRENCY['abbr']}"
            )
        )

        container.add_item(ui.Separator())

        self.add_item(container)