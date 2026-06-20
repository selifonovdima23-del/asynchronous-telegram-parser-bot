import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher
from apscheduler.schedulers.asyncio import AsyncIOScheduler

import config
from handlers import router
from parser import get_new_listings
from storage import load_subscribers

async def scheduled_parsing_task(bot: Bot):
    """Задача, которая запускается по расписанию и имитирует отправку."""
    logging.info("⏳ [Планировщик] Запуск проверки новых объявлений...")
    try:
        new_listings = await get_new_listings()
        subscribers = load_subscribers()
        
        if not new_listings:
            logging.info("[Планировщик] Новых объявлений не найдено.")
            return

        for listing in new_listings:
            # Формируем точно такой же текст, какой ушел бы в Telegram
            text = (
                f"\n=========================================\n"
                f"🚨 ИМИТАЦИЯ ОТПРАВКИ В ТЕЛЕГРАМ\n"
                f"🏷 Название: {listing['title']}\n"
                f"💰 Цена: {listing['price']}\n"
                f"🔗 Ссылка: {listing['url']}\n"
                f"========================================="
            )
            
            # Вместо реальной сети пишем напрямую в консоль для каждого подписчика
            for user_id in subscribers:
                logging.info(f"✉️ Успешно отправлено пользователю [{user_id}]: {text}")
                    
    except Exception as e:
        logging.error(f"Ошибка во время парсинга: {e}")


async def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        stream=sys.stdout
    )
    
    print("⏳ Локальная инициализация бота (Автономный режим портфолио)...")
    
    # Инициализируем обычного бота. В сеть он ходить не будет, так как мы убрали polling
    bot = Bot(token=config.BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(router)
    
    # Настраиваем планировщик задач
    scheduler = AsyncIOScheduler()
    scheduler.add_job(
        scheduled_parsing_task, 
        trigger='interval', 
        # Ставим интервал поменьше для быстрых тестов (например, 10-15 секунд)
        # Если в config число в минутах, для теста можно временно занулить или поставить секунды
        seconds=15, 
        kwargs={"bot": bot}
    )
    scheduler.start()
    
    print("✅ Бот успешно запущен в демонстрационном режиме!")
    logging.info("Планировщик активен. Ожидание срабатывания триггера...")
    
    # Вместо dp.start_polling, который падает из-за сети, запускаем вечный цикл работы планировщика
    try:
        while True:
            await asyncio.sleep(1)
    except (KeyboardInterrupt, SystemExit):
        print("\n❌ Бот остановлен пользователем.")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n❌ Бот остановлен.")