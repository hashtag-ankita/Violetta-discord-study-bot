from src.utility.profile_manager import load_data, save_data
import json

DATA_FILE = "src/data/user_data_economy.json"
data = load_data(DATA_FILE)

def transfer_tokens(sender_id, recipient_id, amount):
    if amount < 0:
        # if negative amount
        return (False, "Transfer failed: Enter a valid amount.")

    if sender_id == recipient_id:
        # if sender and recipient same person
        return (False, "Transfer failed: You cannot transfer to yourself.")

    if data[str(sender_id)]['study_tokens'] < amount:
        # if sender is broke | doesn't have enough study tokens
        return (False, "Transfer failed: You do not have enough study tokens for the transfer.")

    data[str(sender_id)]['study_tokens'] -= amount
    data[str(recipient_id)]['study_tokens'] += amount

    save_data(DATA_FILE, data)

    return (True, "Transfer successful!")