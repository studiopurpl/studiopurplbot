import os
import discord
from discord import app_commands
from flask import Flask
from threading import Thread

# --- WEBSERVER CAPABILITY FOR RENDER ---
app = Flask('')

@app.route('/')
def home():
    return "Bot is alive and running!"

def run():
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)

def keep_alive():
    t = Thread(target=run)
    t.start()
# --------------------------------------

intents = discord.Intents.default()
intents.members = True 

client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

# Reusable function
def get_welcome_text(user_name: str) -> str:
    return (
        f"{user_name}, welcome to the Discord server for STUDIO★PURPL! This is restricted to employees only. By joining, you are agreeing to keep all information, and the work you do related to STUDIO★PURPL and its projects fully confidential.\n\n"
        "Please confirm you've gone through the following so that we can assign work to you.\n"
        "1. The first version of the lore, complete but outdated: https://docs.google.com/document/d/16teANslR9L3CdFkJabdbiYgstN2Q_SDGQ731OAlIfbU/edit?usp=sharing (Please note it's only briefly explained)\n"
        "2. The newer version of the lore: https://docs.google.com/document/d/1GwoagNMplkJqjvk7aPi7C2tPBmWJA5Uc6lhnDWZctDY/edit?usp=sharing"
        "3. The side stories which we won't put in the game (to read after the main story):https://docs.google.com/document/d/1TwDQ-D5xLi1YOiAdfBFuyelypCbnHrSsD3e7SuImm2A/edit?tab=t.0#heading=h.2cqzyccm6rpm"
        "If there is anything you don't understand, you can check out the dictionary in the server, it keeps updating with time and may not have everything. If it isn't, please ping the *Story* role and we'll get to it ASAP.\n"
        "BTW, you may be a part of a particular department, but feel free to share ideas on any of the departments you want! :)\n\n"
        "*Do not reply to this message! It's automated.*"
    )

@client.event
async def on_ready():
    await tree.sync()  # Syncs the slash command with Discord
    print(f'Logged in as {client.user}!')

@client.event
async def on_member_join(member):
    try:
        await member.send(get_welcome_text(member.name))
        print(f"Successfully sent links DM to {member.name}!")
    except discord.Forbidden:
        print(f"Couldn't send a DM to {member.name} because their DMs are closed.")

# Slash command: /welcome
@tree.command(name="welcome", description="Get the STUDIO★PURPL onboarding & lore links sent to your DMs in case you missed them.")
async def welcome_command(interaction: discord.Interaction):
    try:
        await interaction.user.send(get_welcome_text(interaction.user.name))
        # ephemeral=True makes the confirmation visible only to the person who ran the command
        await interaction.response.send_message("Sent!", ephemeral=True)
    except discord.Forbidden:
        await interaction.response.send_message("Failed- Please enable DMs from server members in your privacy settings and try again.", ephemeral=True)

keep_alive()
client.run(os.environ.get('BOT_TOKEN'))
