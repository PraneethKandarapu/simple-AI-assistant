from datetime import datetime
import requests
def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_city_weather(city):
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url,timeout=10)
    response.raise_for_status() #will raise HTTPerror if something goes wrong
    return response.text

def get_user_city():
    return "Hyderabad"



#TOOLS = [{},{},{}]

TOOLS = [
    {
        "type":"function",
        "function" : {
            "name":"get_current_time",
            "description":"Returns the current date and time as formatted string.",
            "parameters" : {
                "type" : "object",
                "properties":{},
            }
        }
    },
    {
        "type":"function",
        "function":{
            "name" : "get_city_weather",
            "description" : "Returns the current weather of a given city.",
            # we should pass the parameters to the api
            "parameters" : {
                "type":"object",
                "properties":{
                    "city":{
                        "type":"string",
                        "description" : "City to get the weather for.",
                    }
                },
                "required" : ["city"] #model will know that city parameter is needed to use this function
            }
        }

    },
    {
        "type" : "function",
        "function" :{
            "name":"get_user_city",
            "description" : "Returns the city where the user lives. Use this when the user says 'my city'",
            "parameters" : {"type": "object", "properties":{}}
        }
    }
]



# python dictionary 
# key value pairs
# maps the function names to actual functions
FUNCTION_NAME_TO_MAP = {
    "get_current_time": get_current_time,
    "get_city_weather": get_city_weather,
    "get_user_city" : get_user_city,
}