import json
import os
import urllib.request


def get_api_url(method: str) -> str:
    token = os.environ["TELEGRAM_TOKEN"]
    base_url = os.environ.get(
        "TELEGRAM_BASE_URL", "https://api.telegram.org"
    ).rstrip("/")
    return f"{base_url}/bot{token}/{method}"


def send_request(method: str, **params) -> dict:
    payload = {k: v for k, v in params.items() if v is not None}
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        get_api_url(method),
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        result = json.loads(resp.read().decode("utf-8"))
    if not result.get("ok"):
        raise RuntimeError(f"Telegram API error: {result}")
    return result["result"]


def get_updates(
    offset: int = 0,
    timeout: int = 30,
    limit: int = 100,
    allowed_updates: list[str] | None = None,
):
    if allowed_updates is None:
        allowed_updates = ["message", "callback_query"]
    return send_request(
        "getUpdates",
        offset=offset,
        timeout=timeout,
        limit=limit,
        allowed_updates=allowed_updates,
    )


def send_message(chat_id: int, text: str, reply_markup: dict | None = None):
    params = {"chat_id": chat_id, "text": text}
    if reply_markup is not None:
        params["reply_markup"] = reply_markup
    return send_request("sendMessage", **params)


def delete_message(chat_id: int, message_id: int):
    return send_request(
        "deleteMessage",
        chat_id=chat_id,
        message_id=message_id,
    )


def answer_callback_query(callback_query_id: str):
    return send_request(
        "answerCallbackQuery",
        callback_query_id=callback_query_id,
    )