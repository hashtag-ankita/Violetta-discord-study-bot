import json
from discord import app_commands, User, Interaction, Embed
from discord.ext import commands

from src.utility.profile_manager import(
    get_user_data,
    create_profile_embed
)

from src.utility.economy_manager import(
    transfer_tokens
)

from src.config.economy_config import(
    MAIN_CURRENCY,
    RARE_CURRENCY,
    XP_CURRENCY
)

from src.handlers.views.balance_view import BalanceView
from src.handlers.views.confirmation_view import ConfirmationView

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

    
    @app_commands.command(name="transfer", description="Transfer Study Tokens to others")
    async def transfer(self, interaction: Interaction, user: User, amount: int):
        # ? Some important conditions to check
        # Condition	                        Expected behaviour
        # ---------                       ------------------
        # * Amount is 0 or negative 	    Reject transfer (Done)
        # * Amount exceeds sender's balance	Reject transfer (Done)
        # * Sender transfers to themselves	Reject transfer (Done)
        # * Recipient is a bot	            Reject transfer (Done)
        # * Recipient has no profile	    Decide whether to reject or create one (Done)
        # * Sender has no profile	        Ask them to create one (Done)
        # Sender clicks Cancel	            No currency changes
        # Someone else clicks Confirm	    Reject interaction
        # Sender clicks Confirm twice	    Process only once

        # If amount is 0 or negative
        if amount <= 0:
            await interaction.response.send_message(
                "Amount can only be positive integers! Please try again with valid values.",
                ephemeral=True
            )
            return

        # checking if the recipient is a bot
        if user.bot:
            await interaction.response.send_message(
                "You cannot transfer study tokens to a bot!",
                ephemeral=True
            )
            return

        # Checking if the recipient is the sender themselves
        if user == interaction.user:
            await interaction.response.send_message(
                "Ooh ooh! Sneaky one, you cannot transfer study tokens to yourself!",
                ephemeral=True
            )
            return

        # Checking if sender has profile
        sender_data = get_user_data(user_id=interaction.user.id, file_path=self.data_file)

        if sender_data is None:
            create_profile_prompt = create_profile_embed(interaction.user)
            await interaction.response.send_message(embed=create_profile_prompt, ephemeral=True)
            return

        # Checking if recipient has profile
        recipient_data = get_user_data(user_id=user.id, file_path=self.data_file)

        if recipient_data is None:
            await interaction.response.send_message(
                f"Transfer failed: {user.display_name} does not have a profile yet! Ask them to create their profile or verify if it is the right user.",
                ephemeral=True
            )
            return

        # Check if sender has enough to transfer
        if amount > sender_data.get('study_tokens', 0):
            await interaction.response.send_message(
                "You do not have enough study tokens to make the transfer!",
                ephemeral=True
            )
            return

        async def handle_transfer_callback(interaction):
            success, message = transfer_tokens(
                sender_id=interaction.user.id,
                recipient_id=user.id,
                amount=amount
            )

            if not success:
                await interaction.followup.send(
                    message,
                    ephemeral=True
                )
                return

            left_amount = sender_data['study_tokens'] - amount

            await interaction.followup.send(
                f"Successfully transfered **{amount:,} study tokens** to {user.display_name}!\n"
                f"-# You have {left_amount:,} study tokens left.",
                ephemeral=True
            )

            # ? Will either make it such that it logs in a particular channel or
            # ? doesn't send this at all
            await interaction.channel.send(
                f"{interaction.user.mention} has successfully transferred {amount:,} study tokens to {user.mention}."
            )

        # if it passes all above checks and proceeds to transfer
        # ! start here next time
        confirmation_view = ConfirmationView(
            user=interaction.user,
            confirmation_message={'title': "Transfer confirmation", 'content': f"{interaction.user.mention}, are you sure you want to transfer **{amount:,} study tokens** to {user.mention}?"},
            recipient=user,
            confirm_callback=handle_transfer_callback
        )
    
        await interaction.response.send_message(
            view=confirmation_view,
            ephemeral=True
        )

async def setup(bot):
    await bot.add_cog(economyCommandsCog(bot))