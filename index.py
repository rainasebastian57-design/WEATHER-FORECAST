import requests 

def geo_coordinates(city_name):
    geo_url=("https://geocoding-api.open-meteo.com/v1/search")
    params={"name":city_name , "count":1}
    response=requests.get(geo_url,params=params)
    data=response.json()
    if "results" in data :
        location=data["results"][0]
        return location["latitude"],location["longitude"],location["country"]
    else:
        return None
    
def weather_forecast(latitude,longitude):
    weather_url="https://api.open-meteo.com/v1/forecast"
    params={
        "latitude":latitude,
        "longitude":longitude,
        "current_weather":True
    }
    response=requests.get(weather_url,params=params)
    data=response.json()
    if "current_weather" in data:
        return data["current_weather"]
    else:
        return None
    
city_name=input("Enter city name: ")
coordinates=geo_coordinates(city_name)
latitude,longitude,country=coordinates
try:
    weather=weather_forecast(latitude,longitude)

    print(f"Current weather in {city_name}:")
    print(f"Temperature: {weather['temperature']}°C")
    print(f"Windspeed: {weather['windspeed']} km/h")
    print(f"Wind Direction: {weather['winddirection']}°")
except:
    print("Could not retrieve weather data. Please check the city name and try again.")
    
    

