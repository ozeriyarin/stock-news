import requests
import os
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"

stock_api_key = os.environ.get("STOCK_API_KEY")
news_api_key = os.environ.get("NEWS_API_KEY")
twilio_api_key = os.environ.get("TWILIO_API_KEY")
account_sid = os.environ.get("ACCOUNT_SID")
auth_token = os.environ.get("AUTH_TOKEN")


def get_stock_data():
    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": STOCK,
        "apikey": stock_api_key
    }

    response = requests.get("https://www.alphavantage.co/query", params=params)
    response.raise_for_status()
    data = response.json()["Time Series (Daily)"]
    data_list = [value for (key, value) in data.items()]
    yesterday_data = data_list[0]
    yesterday_closing_price = float(yesterday_data["4. close"])
    day_before_yesterday_data = data_list[1]
    day_before_yesterday_closing_price = float(day_before_yesterday_data["4. close"])
    difference = yesterday_closing_price - day_before_yesterday_closing_price
    up_down = "🔺" if difference > 0 else "🔻"
    diff_percent = round((abs(difference) / yesterday_closing_price) * 100)
    if diff_percent >= 5:
        return up_down, diff_percent
    return None, None


def get_news_data():
    params = {
        "q": COMPANY_NAME,
        "apiKey": news_api_key
    }

    response = requests.get("https://newsapi.org/v2/everything", params=params)
    response.raise_for_status()
    articles = response.json()["articles"]
    return articles[:3]


def send_sms(messages):
    client = Client(account_sid, auth_token)
    for message in messages:
        client = Client(account_sid, auth_token)
        message = client.messages.create(
            from_='whatsapp:+14155238886',
            content_sid='MGXXXXXXXXXXXXXXXX',
            to='whatsapp:+12345678901'
        )

def main():
    up_down, diff_percent = get_stock_data()
    if up_down:
        articles = get_news_data()
        messages = [
            f"{STOCK}: {up_down}{diff_percent}%\nHeadline: {article['title']}. \nBrief: {article['description']}"
            for article in articles
        ]
        send_sms(messages)

if __name__ == "__main__":
    main()