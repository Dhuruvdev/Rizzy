import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

class RizzBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        # Load extensions (cogs)
        await self.load_extension("cogs.rizzme_cog")
        # Sync slash commands
        await self.tree.sync()
        print(f"Synced slash commands for {self.user}")

    async def on_ready(self):
        if self.user:
            print(f"Logged in as {self.user} (ID: {self.user.id})")
        print("------")
        # Check OpenRouter API status
        from services.grok_client import GrokClient
        grok = GrokClient()
        # Simple test prompt to verify connection
        print("Checking OpenRouter API status...")
        response = await grok.generate("You are a helpful assistant.", "Say 'API working'", temperature=0.1)
        if response and "Error" not in response:
            print(f"✅ OpenRouter API: Connected and working! (Response: {response.strip()})")
        else:
            print("❌ OpenRouter API: Connection failed. Check your API key or model name.")
        print("------")

if __name__ == "__main__":
    bot = RizzBot()
    if TOKEN:
        bot.run(TOKEN)
    else:
        print("ERROR: DISCORD_TOKEN not found in environment variables.")
