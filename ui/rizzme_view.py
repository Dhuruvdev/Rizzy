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
        # Input Sanitization: Strip whitespace and limit length
        clean_msg = self.received_msg.value.strip()[:1000]
        clean_goal = self.goal.value.strip()[:100] if self.goal.value else None
        
        # Immediate visual feedback with a loading embed
        loading_embed = discord.Embed(
            title="⏳ Generating Rizz...",
            description="Our AI is cooking up the perfect replies for you. This usually takes 2-3 seconds.",
            color=discord.Color.blue()
        )
        await interaction.response.send_message(embed=loading_embed, ephemeral=True)
        
        system_p = PromptBuilder.build_system_prompt()
        user_p = PromptBuilder.build_user_prompt("REPLY", clean_msg, self.tone, self.length, goal=clean_goal)
        
        rizz_options = await self.grok.generate(system_p, user_p)
        
        embed = discord.Embed(title="💘 Your Rizz Replies", description=f"```\n{rizz_options}\n```", color=discord.Color.pink())
        embed.set_footer(text=f"Tone: {self.tone} | Length: {self.length}")
        
        await interaction.edit_original_response(embed=embed)

class RizzCreateModal(ui.Modal, title="✨ Create New Rizz"):
    intent = ui.TextInput(label="What do you want to write?", style=discord.TextStyle.short, required=True, placeholder="e.g. First DM rizz for a crush")
    vibe = ui.TextInput(label="Extra vibe (optional)", style=discord.TextStyle.short, required=False, placeholder="Hinglish, short, confident")

    def __init__(self, tone, length):
        super().__init__()
        self.tone = tone
        self.length = length
        self.grok = GrokClient()

    async def on_submit(self, interaction: discord.Interaction):
        # Input Sanitization
        clean_intent = self.intent.value.strip()[:500]
        clean_vibe = self.vibe.value.strip()[:100] if self.vibe.value else None
        
        # Immediate visual feedback with a loading embed
        loading_embed = discord.Embed(
            title="✨ Cooking your rizz...",
            description="Generating 5 fresh options just for you.",
            color=discord.Color.blue()
        )
        await interaction.response.send_message(embed=loading_embed, ephemeral=True)
        
        system_p = PromptBuilder.build_system_prompt()
        user_p = PromptBuilder.build_user_prompt("CREATE", clean_intent, self.tone, self.length, extra=clean_vibe)
        
        rizz_options = await self.grok.generate(system_p, user_p)
        
        embed = discord.Embed(title="💘 Your New Rizz", description=f"```\n{rizz_options}\n```", color=discord.Color.pink())
        embed.set_footer(text=f"Tone: {self.tone} | Length: {self.length}")
        
        await interaction.edit_original_response(embed=embed)

class RizzCustomModal(ui.Modal, title="🛠️ Custom Rizz"):
    prompt_input = ui.TextInput(label="Your custom prompt", style=discord.TextStyle.paragraph, required=True, placeholder="e.g. Write a rizz for my gym crush who likes anime")

    def __init__(self, tone, length):
        super().__init__()
        self.tone = tone
        self.length = length
        self.grok = GrokClient()

    async def on_submit(self, interaction: discord.Interaction):
        # Input Sanitization
        clean_prompt = self.prompt_input.value.strip()[:1000]
        
        # Immediate visual feedback with a loading embed
        loading_embed = discord.Embed(
            title="🛠️ Building custom rizz...",
            description="Analyzing your request and crafting the perfect response.",
            color=discord.Color.blue()
        )
        await interaction.response.send_message(embed=loading_embed, ephemeral=True)

        system_p = PromptBuilder.build_system_prompt()
        user_p = PromptBuilder.build_user_prompt("CREATE", clean_prompt, self.tone, self.length)
        rizz_options = await self.grok.generate(system_p, user_p)
        embed = discord.Embed(title="💘 Custom Rizz", description=f"```\n{rizz_options}\n```", color=discord.Color.pink())
        embed.set_footer(text=f"Tone: {self.tone} | Length: {self.length}")
        
        await interaction.edit_original_response(embed=embed)

class RizzMeView(ui.View):
    def __init__(self, tone="Funny", length="Medium"):
        super().__init__(timeout=None)
        self.tone = tone
        self.length = length

    @ui.button(label="📨 Reply Mode", style=discord.ButtonStyle.primary)
    async def reply_btn(self, interaction: discord.Interaction, button: ui.Button):
        await interaction.response.send_modal(RizzReplyModal(self.tone, self.length))

    @ui.button(label="✨ Create Mode", style=discord.ButtonStyle.success)
    async def create_btn(self, interaction: discord.Interaction, button: ui.Button):
        await interaction.response.send_modal(RizzCreateModal(self.tone, self.length))

    @ui.button(label="🛠️ Custom", style=discord.ButtonStyle.secondary)
    async def custom_btn(self, interaction: discord.Interaction, button: ui.Button):
        await interaction.response.send_modal(RizzCustomModal(self.tone, self.length))

