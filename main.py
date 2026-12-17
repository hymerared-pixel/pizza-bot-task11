from sqlite_storage import SQLiteStorage
from bot.dispatcher import Dispatcher
from bot.long_polling import start_long_polling
from bot.handlers.start_command import StartCommand
from bot.handlers.callback_handler import CallbackHandler


def main():
    storage = SQLiteStorage()
    dispatcher = Dispatcher()
    dispatcher.add_handlers(
        StartCommand(storage),
        CallbackHandler(storage),
    )
    start_long_polling(dispatcher)


if __name__ == "__main__":
    main()