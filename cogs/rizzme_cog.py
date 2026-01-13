import discord
from discord.ext import commands
from discord import app_commands
from ui.rizzme_view import RizzMeView

class RizzMeCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="rizzme", description="Generate realistic rizz replies or new rizz messages")
    @app_commands.describe(
        tone="Choose the vibe of the response",
        length="How long should the text be?",
        mode="Select a mode or go custom"
    )
    @app_commands.choices(tone=[
        app_commands.Choice(name="🤣 Funny", value="Funny"),
        app_commands.Choice(name="🥶 Cold", value="Cold"),
        app_commands.Choice(name="😭 Soft", value="Soft"),
        app_commands.Choice(name="💀 Savage", value="Savage"),
        app_commands.Choice(name="🇮🇳 Desi", value="Desi"),
        app_commands.Choice(name="💘 Romantic", value="Romantic"),
        app_commands.Choice(name="🔥 Sexy", value="Sexy"),
    ], length=[
        app_commands.Choice(name="Short", value="One-liner"),
        app_commands.Choice(name="Medium", value="Medium"),
        app_commands.Choice(name="Long", value="Long"),
    ], mode=[
        app_commands.Choice(name="📨 Reply Mode", value="REPLY"),
        app_commands.Choice(name="✨ Create New", value="CREATE"),
        app_commands.Choice(name="🛠️ Custom", value="CUSTOM"),
    ])
    async def rizzme(self, interaction: discord.Interaction, tone: str = "Funny", length: str = "Medium", mode: str = "NONE"):
        if mode != "NONE":
            from ui.rizzme_view import RizzReplyModal, RizzCreateModal, RizzCustomModal
            if mode == "REPLY":
                await interaction.response.send_modal(RizzReplyModal(tone, length))
            elif mode == "CREATE":
                await interaction.response.send_modal(RizzCreateModal(tone, length))
            elif mode == "CUSTOM":
                await interaction.response.send_modal(RizzCustomModal(tone, length))
            return

        embed = discord.Embed(
            title="💘 Rizz Bot — /rizzme",
            description=f"Current Vibe: **{tone}** | Length: **{length}**\n\nChoose your mode below:",
            color=discord.Color.pink()
        )
        await interaction.response.send_message(embed=embed, view=RizzMeView(tone, length), ephemeral=True)

    @app_commands.command(name="rizz", description="Alias for /rizzme")
    async def rizz_alias(self, interaction: discord.Interaction):
        await self.rizzme.callback(self, interaction)

async def setup(bot):
    await bot.add_cog(RizzMeCog(bot))
