from sqlite_storage import SQLiteStorage
from bot.dispatcher import Dispatcher
from bot.long_polling import start_long_polling
from bot.handlers.start_command import StartCommand
from bot.handlers import PizzaHandler, SizeHandler, DrinkHandler


def main():
    storage = SQLiteStorage()
    dispatcher = Dispatcher()
    dispatcher.add_handlers(
        StartCommand(storage),
        PizzaHandler(storage),
        SizeHandler(storage),
        DrinkHandler(storage),
    )
    start_long_polling(dispatcher)


if __name__ == "__main__":
    main()