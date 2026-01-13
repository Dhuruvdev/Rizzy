import discord
from discord.ext import commands
from discord import app_commands
from ui.rizzme_view import RizzMeView

class RizzMeCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="rizzme", description="Generate realistic rizz replies or new rizz messages")
    async def rizzme(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title="💘 Rizz Bot — /rizzme",
            description="Choose what you want and generate replies.",
            color=discord.Color.pink()
        )
        await interaction.response.send_message(embed=embed, view=RizzMeView(), ephemeral=True)

    @app_commands.command(name="rizz", description="Alias for /rizzme")
    async def rizz_alias(self, interaction: discord.Interaction):
        await self.rizzme(interaction)

async def setup(bot):
    await bot.add_cog(RizzMeCog(bot))
