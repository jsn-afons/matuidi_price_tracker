from bs4 import BeautifulSoup
import requests
import smtplib
import datetime
import time
import os
from dotenv import load_dotenv

load_dotenv()

URL = "https://www.futbin.com/26/player/18873/matuidi"

# GET TIME
today = datetime.datetime.now()

smtp_server = "smtp.gmail.com"
smtp_port = 465
smtp_username = os.getenv("SENDER_EMAIL")
receiver_email = os.getenv("RECEIVER_EMAIL")
smtp_password = os.getenv("GMAIL_PASSWORD")


def send_email(body):
    with smtplib.SMTP_SSL(smtp_server, smtp_port) as server:
        server.login(smtp_username, smtp_password)
        server.sendmail(smtp_username,receiver_email, body)


while True:
    try:
        response = requests.get(URL)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, "html.parser")
        html_ans = soup.select_one("div.price")
        currency_raw = html_ans.text.strip()
        price = int(currency_raw.replace(",", ""))

        # Messages
        sell_subject = f"Matuidi is up ${price}"
        sell_message = f"Go sell Matuidi Right now and make some Mulla!!!"
        buy_subject = f"Matuidi is down ${price}"
        buy_message = f"Go buy Matuidi Right now he's dirt cheap!!!"
        subject = ""
        message = ""
        
        
        if int(price) >= 200000:
            subject= sell_subject
            message = sell_message
            body = f"Subject: {subject}\n\n{message}"
            send_email(body)
        elif int(price) <= 180000:
            subject = buy_subject
            message = buy_message
            body = f"Subject: {subject}\n\n{message}"
            send_email(body)
        else:
            print(f"Do Nothing the price is currently {price}")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching the URL: {e}")
        exit()
    time.sleep(3600)
