# Rizz Bot

## Overview

Rizz Bot is a Discord bot that generates realistic, human-like flirty/texting ("rizz") replies using the Grok API. The bot is designed to sound like a confident friend texting, not an AI, with Gen-Z texting vibes. It supports two main modes: Reply Mode (responding to messages someone received) and Create Mode (generating new rizz based on intent). The bot uses Discord's modern interaction components including slash commands, modals, and embeds.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Bot Framework
- **Framework**: discord.py 2.4+ with modern slash command support
- **Entry Point**: `bot.py` contains the main bot class `RizzBot` that extends `commands.Bot`
- **Command Sync**: Slash commands are synced globally via `setup_hook()`

### Modular Architecture
The codebase follows a clean separation of concerns:

1. **Cogs** (`cogs/`): Discord command handlers
   - `rizzme_cog.py`: Handles the `/rizzme` slash command with tone, length, and mode options

2. **Services** (`services/`): Business logic and external API communication
   - `grok_client.py`: Async HTTP client for Grok API text generation
   - `prompt_builder.py`: Constructs system and user prompts for the AI

3. **UI** (`ui/`): Discord interaction components
   - `rizzme_view.py`: Contains modals for Reply Mode, Create Mode, and Custom Mode

### Command Flow
1. User invokes `/rizzme` with optional parameters (tone, length, mode)
2. If mode is specified, appropriate modal opens immediately
3. If no mode, an embed with mode selection buttons is shown
4. User input is processed through `PromptBuilder` and sent to Grok API
5. Response is formatted and returned as an ephemeral embed

### AI Integration Pattern
- System prompt enforces personality rules (no AI mentions, Gen-Z style, safety guidelines)
- User prompt constructed dynamically based on mode, input, and selected options
- Temperature set to 0.9 for creative, varied responses
- Always returns exactly 5 numbered options

## External Dependencies

### APIs
- **Grok API** (`api.x.ai`): Text generation using `grok-2-1212` model
  - Requires `GROK_API_KEY` environment variable
  - Endpoint: `https://api.x.ai/v1/chat/completions`

### Discord
- Requires `DISCORD_TOKEN` environment variable
- Uses Message Content intent for potential future features

### Python Packages
- `discord.py`: Discord API wrapper with slash command support
- `httpx`: Async HTTP client for API calls
- `python-dotenv`: Environment variable management

### Environment Variables Required
- `DISCORD_TOKEN`: Bot authentication token
- `GROK_API_KEY`: Grok API authentication key