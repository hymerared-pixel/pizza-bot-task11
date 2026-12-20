from bot import telegram_bot_api
from bot.catalog import PIZZA_LABELS, SIZE_LABELS, DRINK_LABELS
from bot.handler import Handler, HandlerStatus
from storage import Storage


class DrinkHandler(Handler):
    def __init__(self, storage: Storage):
        self.storage = storage

    def can_handle(self, update: dict) -> bool:
        if "callback_query" not in update:
            return False
        data = update["callback_query"].get("data", "")
        return data in DRINK_LABELS

    def handle(self, update: dict) -> HandlerStatus:
        cq = update["callback_query"]
        chat_id = cq["message"]["chat"]["id"]
        message_id = cq["message"]["message_id"]
        callback_id = cq["id"]
        user_id = cq["from"]["id"]
        data = cq["data"]

        self.storage.update_order(user_id, drink=data)
        order = self.storage.get_order(user_id)

        pizza_label = PIZZA_LABELS.get(order.get("pizza"), "—")
        size_label = SIZE_LABELS.get(order.get("size"), "—")
        drink_label = DRINK_LABELS.get(order.get("drink"), "—")

        total_text = (
            "Ваш заказ:\n"
            f"Пицца: {pizza_label}\n"
            f"Размер: {size_label}\n"
            f"Напиток: {drink_label}"
        )

        telegram_bot_api.delete_message(chat_id=chat_id, message_id=message_id)
        telegram_bot_api.send_message(
            chat_id=chat_id,
            text=total_text,
            reply_markup=None,
        )
        telegram_bot_api.answer_callback_query(callback_query_id=callback_id)
        return HandlerStatus.STOP