import requests
from config import API_KEY

BASE="https://api.openweathermap.org/data/2.5"

def weather(city):
    return requests.get(f"{BASE}/weather",params={"q":city,"appid":API_KEY,"units":"metric"}).json()

def aqi(lat,lon):
    return requests.get(f"{BASE}/air_pollution",params={"lat":lat,"lon":lon,"appid":API_KEY}).json()
    
def forecast(city):
    return requests.get(f"{BASE}/forecast",params={"q": city,"appid": API_KEY,"units": "metric"}).json()