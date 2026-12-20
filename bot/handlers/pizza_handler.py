from bot import telegram_bot_api
from bot.catalog import PIZZA_LABELS, SIZE_LABELS, make_keyboard
from bot.handler import Handler, HandlerStatus
from storage import Storage


class PizzaHandler(Handler):
    def __init__(self, storage: Storage):
        self.storage = storage

    def can_handle(self, update: dict) -> bool:
        if "callback_query" not in update:
            return False
        data = update["callback_query"].get("data", "")
        return data in PIZZA_LABELS

    def handle(self, update: dict) -> HandlerStatus:
        cq = update["callback_query"]
        chat_id = cq["message"]["chat"]["id"]
        message_id = cq["message"]["message_id"]
        callback_id = cq["id"]
        user_id = cq["from"]["id"]
        data = cq["data"]

        self.storage.update_order(user_id, pizza=data)

        telegram_bot_api.delete_message(chat_id=chat_id, message_id=message_id)
        telegram_bot_api.send_message(
            chat_id=chat_id,
            text="Выберите размер:",
            reply_markup=make_keyboard(SIZE_LABELS),
        )
        telegram_bot_api.answer_callback_query(callback_query_id=callback_id)
        return HandlerStatus.STOP