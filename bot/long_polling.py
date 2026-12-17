from bot import telegram_bot_api
from bot.dispatcher import Dispatcher


def start_long_polling(dispatcher: Dispatcher) -> None:
    offset = 0
    while True:
        updates = telegram_bot_api.get_updates(
            offset=offset,
            timeout=30,
            limit=100,
            allowed_updates=["message", "callback_query"],
        )
        for update in updates:
            dispatcher.dispatch(update)
            offset = update["update_id"] + 1