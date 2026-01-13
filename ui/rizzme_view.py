import discord
from discord import ui
from services.grok_client import GrokClient
from services.prompt_builder import PromptBuilder

class RizzReplyModal(ui.Modal, title="📨 Reply to Message"):
    received_msg = ui.TextInput(label="What did they say?", style=discord.TextStyle.paragraph, required=True, placeholder="e.g. she said: ok")
    goal = ui.TextInput(label="Your goal (optional)", style=discord.TextStyle.short, required=False, placeholder="flirt/comeback/tease")

    def __init__(self, tone, length):
        super().__init__()
        self.tone = tone
        self.length = length
        self.grok = GrokClient()

    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        
        system_p = PromptBuilder.build_system_prompt()
        user_p = PromptBuilder.build_user_prompt("REPLY", self.received_msg.value, self.tone, self.length, goal=self.goal.value)
        
        rizz_options = await self.grok.generate(system_p, user_p)
        
        embed = discord.Embed(title="💘 Your Rizz Replies", description=f"```\n{rizz_options}\n```", color=discord.Color.pink())
        embed.set_footer(text=f"Tone: {self.tone} | Length: {self.length}")
        
        await interaction.followup.send(embed=embed, ephemeral=True)

class RizzCreateModal(ui.Modal, title="✨ Create New Rizz"):
    intent = ui.TextInput(label="What do you want to write?", style=discord.TextStyle.short, required=True, placeholder="e.g. First DM rizz for a crush")
    vibe = ui.TextInput(label="Extra vibe (optional)", style=discord.TextStyle.short, required=False, placeholder="Hinglish, short, confident")

    def __init__(self, tone, length):
        super().__init__()
        self.tone = tone
        self.length = length
        self.grok = GrokClient()

    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        
        system_p = PromptBuilder.build_system_prompt()
        user_p = PromptBuilder.build_user_prompt("CREATE", self.intent.value, self.tone, self.length, extra=self.vibe.value)
        
        rizz_options = await self.grok.generate(system_p, user_p)
        
        embed = discord.Embed(title="💘 Your New Rizz", description=f"```\n{rizz_options}\n```", color=discord.Color.pink())
        embed.set_footer(text=f"Tone: {self.tone} | Length: {self.length}")
        
        await interaction.followup.send(embed=embed, ephemeral=True)

class RizzMeView(ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.tone = "Funny"
        self.length = "Medium"

    @ui.select(
        placeholder="Choose Tone",
        options=[
            discord.SelectOption(label="Funny", value="Funny", emoji="🤣"),
            discord.SelectOption(label="Cold", value="Cold", emoji="🥶"),
            discord.SelectOption(label="Soft", value="Soft", emoji="😭"),
            discord.SelectOption(label="Savage", value="Savage", emoji="💀"),
            discord.SelectOption(label="Desi", value="Desi", emoji="🇮🇳"),
            discord.SelectOption(label="Romantic", value="Romantic", emoji="💘"),
            discord.SelectOption(label="Sexy", value="Sexy", emoji="🔥"),
        ]
    )
    async def tone_select(self, interaction: discord.Interaction, select: ui.Select):
        self.tone = select.values[0]
        await interaction.response.edit_message(view=self)

    @ui.select(
        placeholder="Choose Length",
        options=[
            discord.SelectOption(label="One-liner", value="One-liner"),
            discord.SelectOption(label="Medium (2-3 lines)", value="Medium"),
            discord.SelectOption(label="Long (4-6 lines)", value="Long"),
        ]
    )
    async def length_select(self, interaction: discord.Interaction, select: ui.Select):
        self.length = select.values[0]
        await interaction.response.edit_message(view=self)

    @ui.button(label="📨 Reply to Message", style=discord.ButtonStyle.primary)
    async def reply_btn(self, interaction: discord.Interaction, button: ui.Button):
        await interaction.response.send_modal(RizzReplyModal(self.tone, self.length))

    @ui.button(label="✨ Create New Rizz", style=discord.ButtonStyle.success)
    async def create_btn(self, interaction: discord.Interaction, button: ui.Button):
        await interaction.response.send_modal(RizzCreateModal(self.tone, self.length))
