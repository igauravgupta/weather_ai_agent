import requests

def get_weather(city):
    url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    res= requests.get(url)

    if res.status_code == 200:
        return res.text.strip()
    else:
        return "Could not retrieve weather data."
