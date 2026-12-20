PIZZA_LABELS = {
    "margherita": "Маргарита",
    "pepperoni": "Пепперони",
    "four_cheese": "Четыре сыра",
    "hawaiian": "Гавайская",
    "napoletano": "Наполитано",
}

SIZE_LABELS = {
    "small": "Маленькая",
    "medium": "Средняя",
    "large": "Большая",
}

DRINK_LABELS = {
    "juice": "Сок",
    "mors": "Морс",
    "tea": "Чай",
    "cola": "Кола",
    "none": "Без напитка",
}


def make_keyboard(labels: dict[str, str]) -> dict:
    return {
        "inline_keyboard": [
            [{"text": label, "callback_data": code}]
            for code, label in labels.items()
        ]
    }