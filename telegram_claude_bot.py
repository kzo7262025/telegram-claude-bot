"""Telegram bot powered by Claude"""
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from anthropic import Anthropic
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API keys
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

# Initialize Claude client
claude = Anthropic(api_key=ANTHROPIC_API_KEY)

# Store conversation history per user
conversations = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hello! I'm Qdatura, a Claude-powered Telegram bot. Send me a message and I'll respond!"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Commands:\n"
        "/start - Start the bot\n"
        "/help - Show this help\n"
        "/clear - Clear conversation history\n"
        "Just send a message to chat with Claude!"
    )

async def clear_history(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id in conversations:
        del conversations[user_id]
    await update.message.reply_text("Conversation history cleared!")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_message = update.message.text

    # Initialize conversation history for this user if not exists
    if user_id not in conversations:
        conversations[user_id] = []

    # Add user message to history
    conversations[user_id].append({"role": "user", "content": user_message})

    try:
        # Show typing indicator
        await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")

        # Get response from Claude
        response = claude.messages.create(
            model="claude-3-5-haiku-latest",
            max_tokens=1024,
            messages=conversations[user_id]
        )

        claude_response = response.content[0].text

        # Add Claude's response to history
        conversations[user_id].append({"role": "assistant", "content": claude_response})

        # Send response (handle long messages by splitting)
        if len(claude_response) > 4096:
            for i in range(0, len(claude_response), 4096):
                await update.message.reply_text(claude_response[i:i+4096])
        else:
            await update.message.reply_text(claude_response)

    except Exception as e:
        await update.message.reply_text(f"Error: {str(e)}")

def main():
    # Create application
    application = Application.builder().token(TELEGRAM_TOKEN).build()

    # Add handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("clear", clear_history))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Start bot
    print("Bot started! Press Ctrl+C to stop.")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
