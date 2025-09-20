from telegram.ext import Updater, CommandHandler, CallbackContext

def start_bot(updater: Updater, context: CallbackContext):
	print(update)
	mytext = """Hellow user"

	I have only /start command! =)"""
	updater.message.replay_text(mytext)
	
def main():
	updtr = Updater('8002191671:AAG0V_ipXC8eEIY3ATmee1dLITIuQWyLixI')
    
    updtr.dispatcher.add_handler(CommandHandler("/start", start_bot))

	updtr.start_polling()
	updtr.idle()

if __name__=="__main__"
main()