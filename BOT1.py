from telegram.ext import Updater, CommandHandler

def start_bot(bot, updater):
	print("Hellow")

def main():
	updtr = Updater('8002191671:AAG0V_ipXC8eEIY3ATmee1dLITIuQWyLixI')

	updtr.dispatcher.add_handler(CommandHandler("start", start_bot))

	updtr.start_polling()
	updtr.idle()

if __name__ == "__main__":
    main()