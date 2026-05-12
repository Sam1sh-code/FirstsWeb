import requests
import xml.etree.ElementTree as ET

def get_bbc_news():
    
    url = 'https://feeds.bbci.co.uk/news/rss.xml' #официальный RSS-фид главных новостей BBC
    resp = requests.get(url)
    
    root = ET.fromstring(resp.content)
    news_list = []
    
    
    for item in root.findall('./channel/item')[:15]: #ищем все элементы и берем первые 15 штук
        title = item.find('title').text
        link = item.find('link').text
        
        news_list.append({
            "title": title,
            "url": link,
            "image": "https://via.placeholder.com/300" # В RSS BBC иногда нет картинок напрямую
        })
        
    return news_list
