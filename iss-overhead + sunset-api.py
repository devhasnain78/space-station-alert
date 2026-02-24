from datetime import datetime

import requests
import random

MY_LAT = random.uniform(-90.0, 90.0)
MY_LONG = random.uniform(-180.0, 180.0)

def iss_overhead():
    response = requests.get("http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    location = response.json()

    iss_lat = float(location["iss_position"]["latitude"])
    iss_lng = float(location["iss_position"]["longitude"])

    print(MY_LAT, MY_LONG)
    print(iss_lat, iss_lng)

    if MY_LAT-5 <=iss_lat <= MY_LAT+5 and MY_LONG-5 <= iss_lng <= MY_LONG+5:
        return True


def is_night():
    paramaters = {
        "lat": MY_LAT,
        "lng": MY_LONG,
        "formatted": 0
    }
    data = requests.get("https://api.sunrise-sunset.org/json", params=paramaters)
    data.raise_for_status()
    sunrise = data.json()["results"]["sunrise"]
    sunset = data.json()["results"]["sunset"]
    # day_length = data.json()["results"]["day_length"]
    sunrise_split = int(sunrise.split("T")[1].split(":")[0])
    sunset_split = int(sunset.split("T")[1].split(":")[0])
    time_now = datetime.now().hour

    if sunset_split>=time_now or sunrise_split <= time_now:
        return True

if iss_overhead() and is_night():
    print("Look up in the sky.")
