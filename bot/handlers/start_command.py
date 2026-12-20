from bot import telegram_bot_api
from bot.catalog import PIZZA_LABELS, make_keyboard
from bot.handler import Handler, HandlerStatus
from storage import Storage


class StartCommand(Handler):
    def __init__(self, storage: Storage):
        self.storage = storage

    def can_handle(self, update: dict) -> bool:
        msg = update.get("message")
        return isinstance(msg, dict) and msg.get("text") == "/start"

    def handle(self, update: dict) -> HandlerStatus:
        msg = update["message"]
        chat_id = msg["chat"]["id"]
        user_id = msg["from"]["id"]

        self.storage.clear_order(user_id)

        telegram_bot_api.send_message(
            chat_id=chat_id,
            text="Выберите пиццу:",
            reply_markup=make_keyboard(PIZZA_LABELS),
        )
        return HandlerStatus.STOP