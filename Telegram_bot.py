from typing import Final
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN: Final =  '' # Add your Telegram token here
BOT_USERNAME: Final = '' # Add your Bot username here

async def start_comand(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f'Hello! Thanks fo chatting with me! I am a Bot')

async def help_comand(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f'Please type something so i can respond!')

async def custom_comand(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f'This is a custom command!')

#Responses 

def handle_response(text:str) -> str:
    processed: str = text.lower()

    if 'hello' in processed:
        return 'Hey there!'
    
    if 'how are you' in processed:
        return 'I am good'
    
    if 'i love python' in processed:
        return 'Me too'
    
    return 'I do not undarstand what you wrote...'

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message_type: str = update.message.chat.type
    text:str = update.message.text

    print(f'User ({update.message.chat.id}) in {message_type}: "{text}"')

    if message_type == 'group':
        if BOT_USERNAME in text:
            new_text: str = text.replace(BOT_USERNAME, '').strip()
            response: str = handle_response(new_text)
        else:
            return
    else:
        response: str = handle_response(text)

    print('Bot:', response)
    await update.message.reply_text(response)

async def error(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print(f'Update{update}, caused error {context.error}')

if __name__ == '__main__':
    print('Starting bot...')
    app = Application.builder().token(TOKEN).build()

    #Comands
    app.add_handler(CommandHandler('start', start_comand))
    app.add_handler(CommandHandler('help', help_comand))
    app.add_handler(CommandHandler('custom', custom_comand))

    #Messages 
    app.add_handler(MessageHandler(filters.TEXT, handle_message))

    #Errorhandler
    app.add_error_handler(error)

    #Polls the bot
    print('Polling...')
    app.run_polling(poll_interval=3)