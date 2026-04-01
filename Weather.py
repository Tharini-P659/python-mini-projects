# Python program to find current 
# weather details of any city 
# using openweathermap api 

# import required modules 
import requests, json 

# Enter your API key here 
api_key = "c933ed56e8ebf0eef5dece823984a0c8"

# base_url variable to store url 
base_url = "http://api.openweathermap.org/data/2.5/weather?"

# Give city name 
city_name = input("Enter city name : ") 

# complete_url variable to store 
# complete url address 
complete_url = base_url + "appid=" + api_key + "&q=" + city_name 

# get method of requests module 
# return response object
print(complete_url)
response = requests.get(complete_url) 

# json method of response object 
# convert json format data into 
# python format data 
data = response.json()
print("------------------")
print("Json Data")
print(data)
print("----------------")

# Now x contains list of nested dictionaries 
# Check the value of "cod" key is equal to 
# "404", means city is found otherwise, 
# city is not found 
if data["cod"] != "404": 

	# store the value of "main" 
	# key in variable y 
	record = data["main"] 

	# store the value corresponding 
	# to the "temp" key of y 
	current_temperature = record["temp"] 

	# store the value corresponding 
	# to the "pressure" key of y 
	current_pressure = record["pressure"] 

	# store the value corresponding 
	# to the "humidity" key of y 
	current_humidiy = record["humidity"] 

	# store the value of "weather" 
	# key in variable z 
	record1 = data["weather"] 

	# store the value corresponding 
	# to the "description" key at 
	# the 0th index of z 
	weather_description = record1[0]["description"] 

	# print following values
	print(" Temperature (in kelvin unit) = ",current_temperature)
              
	print(" Temperature (in kelvin unit) = " +
					str(current_temperature) +
		"\n atmospheric pressure (in hPa unit) = " +
					str(current_pressure) +
		"\n humidity (in percentage) = " +
					str(current_humidiy) +
		"\n description = " +
					str(weather_description)) 

else: 
	print(" City Not Found ") 
