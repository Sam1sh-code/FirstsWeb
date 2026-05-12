
import requests
from datetime import datetime
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Папка для сохранения графиков
PLOTS_DIR = "static/plots"
os.makedirs(PLOTS_DIR, exist_ok=True)

# Кэш для графиков
PLOT_CACHE = {}
CACHE_TTL = 300  # 5 минут

def fetch_coin_data(coin: str, days: int):
    """
    Получаем данные из CoinGecko для указанной монеты и периода.
    Возвращаем список словарей с 'date' и 'price'.
    """
    link = f"https://api.coingecko.com/api/v3/coins/{coin}/market_chart"
    params = {"vs_currency": "usd", "days": days, "interval": "daily"}
    
    try:
        response = requests.get(link, params=params)
        if response.status_code == 429:
            raise Exception("Rate limit exceeded. Try again later.")
        response.raise_for_status()
        data = response.json()
        
        if "prices" not in data:
            raise Exception(f"No 'prices' in API response for {coin} ({days} days)")

        formatted = [
            {"date": datetime.fromtimestamp(p[0]/1000).strftime("%d %b"), "price": p[1]}
            for p in data["prices"]
        ]
        # print(formatted)
        return formatted
    except Exception as e:
        print(f"[fetch_coin_data error] {e}")
        return []

def generate_crypto_plot(coin: str, days: int, filename: str):
    """
    Генерация PNG графика для монеты и сохранение в static/plots
    """
    key = (coin, days)
    
    # Используем кэш
    if key in PLOT_CACHE:
        return PLOT_CACHE[key]

    data = fetch_coin_data(coin, days)
    if not data:
        return None

    dates = [d["date"] for d in data]
    prices = [d["price"] for d in data]

    plt.figure(figsize=(8,4))
    plt.style.use('dark_background')
    plt.plot(dates, prices, color="#007aff", linewidth=2)
    plt.xticks(rotation=45)
    plt.title(f"{coin.capitalize()} Price ({days}D)")
    plt.tight_layout()

    path = os.path.join(PLOTS_DIR, filename)
    plt.savefig(path, transparent=True)
    plt.close()

    # Сохраняем в кэш
    PLOT_CACHE[key] = filename
    return filename

def get_cached_plot(coin: str, days: int):
    """
    Возвращаем имя файла графика из кэша или создаем заново
    """
    filename = f"{coin}_{days}D.png"
    full_path = os.path.join(PLOTS_DIR, filename)
    if not os.path.exists(full_path):
        generate_crypto_plot(coin, days, filename)
    return filename

def get_crypto_data():
    # Список топ-монет (можно расширить)
    symbols = ["BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT", "ADAUSDT", "XRPUSDT"]
    results = []
    
    for symbol in symbols:
        # Получаем данные за 7 дней (интервал 1d)
        url = f"https://api.binance.com/api/v3/klines?symbol={symbol}&interval=1d&limit=7"
        res = requests.get(url).json()
        
        prices = [float(day[4]) for day in res] # Close prices
        current_price = prices[-1]
        expected_price = sum(prices) / len(prices) # Среднее арифм.
        
        results.append({
            "symbol": symbol.replace("USDT", ""),
            "current": round(current_price, 2),
            "expected": round(expected_price, 2),
            "change": round(((expected_price - current_price) / current_price) * 100, 2)
        })
    return results


def get_fear_greed_index():
    res = requests.get("https://api.alternative.me/fng/").json()
    value = res['data'][0]['value']
    status = res['data'][0]['value_classification']
    return {"value": value, "status": status}

def get_cmc_fear_greed_index(api_key):
    url = "https://pro-api.coinmarketcap.com/v3/fear-and-greed/latest"
    headers = {
        'Accepts': 'application/json',
        'X-CMC_PRO_API_KEY': "99acd3822b014056b60c3e0b4bb5e622", # Твой ключ
    }
    
    try:
        response = requests.get(url, headers=headers)
        data = response.json()
        
        # Парсим ответ CMC
        value = data['data']['value']
        status = data['data']['value_classification']
        
        return {"value": int(value), "status": status}
    except Exception as e:
        print(f"Ошибка: {e}")
        return None
        
def get_crypto_predictions():
    #монетки 
    symbols = ["BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT", "ADAUSDT", "XRPUSDT", "TONUSDT", "NEARUSDT", "UNIUSDT", "DOGEUSDT"]
    results = []
    
    for symbol in symbols:
        try:
            
            url = f"https://api.binance.com/api/v3/klines?symbol={symbol}&interval=1d&limit=7"
            res = requests.get(url).json()
            
           
            prices = [float(day[4]) for day in res]      #Закрывающие цены
            current_price = prices[-1]
            
            
            expected_price = sum(prices) / len(prices)          #среднее арифметическое за 7 дней
            
            
            change_percent = ((expected_price - current_price) / current_price) * 100      #Вычисляем процент изменения
            
            results.append({
                "name": symbol.replace("USDT", ""), # убираю usdt для красоты (BTC, ETH)
                "current": f"${current_price:,.2f}",
                "expected": f"${expected_price:,.2f}",
                "change": round(change_percent, 2),
                "trend": "up" if change_percent > 0 else "down"
            })
        except Exception as e:
            print(f"Ошибка с {symbol}: {e}")
            continue
            
    return results