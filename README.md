# Telegram Claude Bot (Qdatura)

A simple Telegram bot powered by Claude AI.

## Setup

### 1. Prerequisites
- Python 3.8+
- Telegram bot token from @BotFather
- Anthropic API key from https://console.anthropic.com/

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure environment variables
Create a `.env` file in the project root:
```bash
cp .env.template .env
```

Edit `.env` and add your API keys:
```
TELEGRAM_TOKEN=your_telegram_bot_token_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
```

### 4. Run the bot locally
```bash
python telegram_claude_bot.py
```

## Deployment

### Railway (Recommended)

1. Push code to GitHub
2. Sign up at [railway.app](https://railway.app)
3. Create new project from GitHub repo
4. Add environment variables in Railway dashboard:
   - `TELEGRAM_TOKEN`
   - `ANTHROPIC_API_KEY`
5. Deploy!

### Render

1. Sign up at [render.com](https://render.com)
2. Create new Web Service
3. Connect your GitHub repo
4. Configuration:
   - Environment: Python 3
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python telegram_claude_bot.py`
5. Add environment variables in Render dashboard
6. Create Web Service

### Using Docker

```bash
docker build -t telegram-claude-bot .
docker run -d --env-file .env telegram-claude-bot
```

## Bot Commands

- `/start` - Start the bot
- `/help` - Show help
- `/clear` - Clear conversation history

## Notes

- Conversation history is stored in memory (will reset on restart)
- For production, consider adding persistent storage (database)
- Rate limiting recommended for production use
- The bot uses Claude 3.5 Haiku by default (fast & cost-effective)
