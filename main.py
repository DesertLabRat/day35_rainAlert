import requests
import smtplib
import os
from dotenv import load_dotenv

load_dotenv()
MY_EMAIL = os.getenv("MY_EMAIL")
MY_PASSWORD = os.getenv("MY_PASSWORD")
api_key = os.getenv("API_KEY")
MY_LAT = 38.890101
MY_LON = -121.074179
OWM_ENDPOINT = "https://api.openweathermap.org/data/2.5/forecast?" #lat={lat}&lon={lon}&appid={API key}
PARAMETERS = {
    "lat": MY_LAT,
    "lon": MY_LON,
    "cnt": 4,
    "appid": api_key,
}

response = requests.get(OWM_ENDPOINT, params=PARAMETERS)
response.raise_for_status()
data = response.json()
wx_data = data['list']

for wx in wx_data:
    wx_id = wx['weather'][0]["id"]
    desc = wx['weather'][0]['description']
    if wx_id < 700:
        connection = smtplib.SMTP('smtp.gmail.com', 587)
        connection.starttls()
        connection.login(user=MY_EMAIL, password=MY_PASSWORD)
        connection.sendmail(from_addr=MY_EMAIL,
                            to_addrs=MY_EMAIL,
                            msg=f"Subject:Weather today \n\nForecast {wx_id} - bring an umbrella - {desc}")