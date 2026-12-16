
import os
import discord
from discord import app_commands

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

@tree.command(
    name="challenge",
    description="Start your DM challenge"
)
async def challenge(interaction: discord.Interaction):
    try:
        await interaction.user.send(
            "Your DM challenge has started! 🎉"
        )
        await interaction.response.send_message(
            "Check your DMs! One message sent.",
            ephemeral=True
        )
    except discord.Forbidden:
        await interaction.response.send_message(
            "I couldn't DM you. Check your privacy settings.",
            ephemeral=True
        )

@client.event
async def on_ready():
    await tree.sync()
    print(f"Logged in as {client.user}")

if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN is missing")

client.run(TOKEN)
