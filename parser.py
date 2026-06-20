import asyncio
import random
import logging

logger = logging.getLogger(__name__)

# Название функции должно быть строго get_new_listings
async def get_new_listings():
    """
    Тестовая функция-заглушка для автономного режима.
    Имитирует парсинг и возвращает фейковое объявление.
    """
    # Имитируем небольшую задержку сети в 1 секунду
    await asyncio.sleep(1.0)
    
    # Генерируем случайный ID, чтобы имитировать уникальность
    fake_id = str(random.randint(10000000, 99999999))
    
    mock_listing = {
        "id": fake_id,
        "title": "Porsche Macan, 2020",
        "price": "5 450 000 ₽",
        # Обрати внимание: в bot.py используется ключ listing['url']
        "url": "https://www.avito.ru/fake_porsche_macan", 
        "description": "2.0 AMT (252 л.с.), бензин. Отличное состояние."
    }
    
    # Всегда возвращаем объявление для стабильного теста
    return [mock_listing]