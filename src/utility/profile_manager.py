import json
import discord
import os


def create_profile_embed(user):
    embed = discord.Embed(
        title="Profile Not Found",
        description=f"{user.display_name} doesn't have a profile yet. Please create one using </create-profile:1577074209727844554>.",
        color=discord.Color.red()
    )
    return embed

def load_data(file_path):
    if not os.path.exists(file_path):
        return {}
    with open(file_path, "r") as f:
        return json.load(f)

def save_data(file_path, data):
    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)

def get_user_data(file_path, user_id):
    data = load_data(file_path)
    user_id_str = str(user_id)
    if user_id_str not in data:
        return None
    return data[user_id_str]

def create_user_profile(file_path, user_id, nickname=None, bio=None):
    data = load_data(file_path)
    user_id_str = str(user_id)

    if user_id_str in data:
        return False  # User already has a profile

    # Create the user's profile
    data[user_id_str] = {
        "name": nickname,
        "bio": bio,
        "study_tokens": 0,
        "gems": 0,
        "braincells": 0,
        "level": 0
    }

    save_data(file_path, data)
    return True  # Profile created successfully


def update_user_field(data_file, user_id, field, value):
    allowed_fields = {"name", "bio"}

    if field not in allowed_fields:
        raise ValueError("Invalid profile field.")

    data = load_data(data_file)
    user_id_str = str(user_id)

    if user_id_str not in data:
        raise ValueError("User profile does not exist.")

    data[user_id_str][field] = value

    save_data(data_file, data)

