# CryptoIntelligence Dashboard v2.0
**Автор:** Sasha (chepakalex) Чепак Александр
**Стек:** FastAPI, PostgreSQL, Docker, BeautifulSoup4, Jinja2.

### Функционал:
- 📊 **Real-time Crypto:** Мониторинг цен с Binance API.
- **Price Prediction:** Алгоритм расчета ожидаемой цены на основе скользящего среднего за 7 дней.
- **News Feed:** Парсинг мировых новостей в реальном времени.
- **Fear & Greed Index:** Интеграция актуального индекса рыночных настроений.
- 🐳 **Dockerized:** Быстрый запуск в изолированном контейнере.

### Запуск:
1. `docker-compose up --build`
2. Открыть `localhost:8000`