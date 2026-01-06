import requests
from twilio.rest import Client
from datetime import datetime,timedelta
from dotenv import load_dotenv
import os

load_dotenv()

STOCK_ENDPOINT = os.getenv("STOCK_ENDPOINT")
NEWS_ENDPOINT = os.getenv("NEWS_ENDPOINT")

API_KEY_STOCK = os.getenv("API_KEY_STOCK")
API_KEY_NEWS = os.getenv("API_KEY_NEWS")

account_sid = os.getenv("account_sid")
auth_token = os.getenv("auth_token")

SENDER_PHONE_NUM = os.getenv("SENDER_PHONE_NUM")
RECIPIENT_PHONE_NUM = os.getenv("RECIPIENT_PHONE_NUM")

messaging_service_sid = os.getenv("messaging_service_sid")

STOCK_NAME = "NVDA"
client = Client(account_sid, auth_token)

today = datetime.now()
two_days_ago = today - timedelta(days=2)
formatted_date_2_days = two_days_ago.strftime('%Y-%m-%d')

yesterday = today - timedelta(days=1)
formatted_date_yesterday = yesterday.strftime('%Y-%m-%d')


    ## STEP 1: Use https://www.alphavantage.co/documentation/#daily
# When stock price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").

#TODO 1. - Get yesterday's closing stock price. Hint: You can perform list comprehensions on Python dictionaries. e.g. [new_value for (key, value) in dictionary.items()]

url = f'{STOCK_ENDPOINT}?function=TIME_SERIES_DAILY&symbol={STOCK_NAME}&interval=5min&apikey={API_KEY_STOCK}'
stock_response = requests.get(url)
stock_response.raise_for_status()
data =stock_response.json()

url = f'{NEWS_ENDPOINT}?q={STOCK_NAME}&apikey={API_KEY_NEWS}'
news_response = requests.get(url)
news_response.raise_for_status()
news_data = news_response.json()


#TODO 2. - Get the day before yesterday's closing stock price

days_ago_2 =data["Time Series (Daily)"][f"{formatted_date_2_days}"]
days_ago_2_close = float(days_ago_2["4. close"])

days_ago_1 =data["Time Series (Daily)"][f"{formatted_date_yesterday}"]
days_ago_1_close = float(days_ago_2["4. close"])

#TODO 3. - Find the positive difference between 1 and 2. e.g. 40 - 20 = -20, but the positive difference is 20. Hint: https://www.w3schools.com/python/ref_func_abs.asp

change_in_value = days_ago_1_close - days_ago_2_close

#TODO 4. - Work out the percentage difference in price between closing price yesterday and closing price the day before yesterday.

percent_change_in_value = days_ago_1_close/days_ago_2_close

#TODO 6. - Instead of printing ("Get News"), use the News API to get articles related to the COMPANY_NAME.



if percent_change_in_value>5 or percent_change_in_value<5:
    news = news_data["articles"][1]
    print(news["description"])

    if percent_change_in_value>0:
        message = client.messages.create(
            messaging_service_sid=messaging_service_sid,
            body=f'{STOCK_NAME}: 🔺{percent_change_in_value}%\nHeadline: {news["title"]}. \n{news["description"]}',
            from_=f"{SENDER_PHONE_NUM}",
            to=f"{RECIPIENT_PHONE_NUM}",
        )
    elif percent_change_in_value < 0:
        message = client.messages.create(
            messaging_service_sid=messaging_service_sid,
            body=f'{STOCK_NAME}: 🔻{percent_change_in_value}%\nHeadline: {news["title"]}. \n{news["description"]}',
            from_=f"{SENDER_PHONE_NUM}",
            to=f"{RECIPIENT_PHONE_NUM}",
        )
