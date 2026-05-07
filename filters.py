import re
from config import BAD_WORDS

def check_message(text: str) -> bool:
    """Возвращает True, если в тексте есть запрещенные слова."""
    # Очистка текста от лишних символов для обхода простых фильтров
    clean_text = re.sub(r'[^\w\s]', '', text).lower()
    for word in BAD_WORDS:
        if word in clean_text:
            return True
    return False