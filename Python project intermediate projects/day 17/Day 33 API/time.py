import requests
import datetime

my_lat = 28.613939
my_long  = 77.209023


parameters = {
    "lat" : my_lat,
    "long" : my_long,
    "formatted" : 0 ,
}

response = requests.get("https://api.sunrise-sunset.org/json?lat=36.7201600&lng=-4.4203400", params= parameters)

response.raise_for_status()
data = response.json()
sunrise = data["results"]["sunrise"].split("T")[1].split(":")[0]
sunset = data["results"]["sunset"].split("T")[1].split(":")[0]



print(sunrise)
print(sunset)



