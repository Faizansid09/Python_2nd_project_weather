import requests
api="6891828da8a2f87b8ddf8909dbe8c9d1"
base="http://api.openweathermap.org/data/2.5/weather"
city=input("Enter City: ")
url=f"{base}?q={city}&appid={api}&units=metric"
response=requests.get(url)
data=response.json()
if data["cod"]==200:
    main=data["main"]
    weather=data["weather"][0]
    wind=data["wind"]
    print("---------WEATHER DASHBOARD----------")
    print("CITY-----",city)
    print("TEMPERATURE-----:",main['temp'],"^C")
    print("HUMIDITY-----:",main['humidity'],"%")
    print("WIND SPEED-----:",wind['speed'],"M/S")
    print(f"CONDITION-----: {weather['description'].title()}")

else:
    print("CITY NOT FOUND")