from openai import OpenAI
from dotenv import load_dotenv
from src.weather import get_weather
import json
from validators.output_format import ResponseFormat

load_dotenv()
client = OpenAI()

# tools mapping for fteching weather data
available_functions = {
    "get_weather_function": get_weather,
}

# system prompt defining the AI's behavior
SYSTEM_PROMPT = """
You are an AI assistant that provides accurate weather information.
You are only provide weather data when asked.
You will use available functions to fetch the data.
Output format: {"step":"THINKING"|"RETRIEVING"|"ANSWER", "message":string}
You will do one step at a time.


-- available functions --
1. get_weather_function(city: string) -> string


example1:
User: What's the weather in Paris?
AI: {"step":"THINKING", "message":"I need to fetch the weather data for Paris."}
AI: {"step":"RETRIEVING", "message":"Geetting weather data for Paris.", "city":"Paris", function:"get_weather_function"}
AI: {"step":"FUNCTION", "name":"get_weather_function", "content":"Sunny 25°C"}
AI: {"step":"ANSWER", "message":"The weather in Paris is Sunny 25°C."}


example2:
User: Can do write code for me?
AI: {"step":"ANSWER", "message":"I'm sorry, I can only provide weather information."}
"""

# global messsage history
messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
]

# global logs 
logs = []

# main interaction loop
user_input = input("Enter your prompt: ")
messages.append({"role": "user", "content": user_input})  
while(True):
    # call the OpenAI API
    response = client.chat.completions.parse(
        model="gpt-4o",
        messages=messages,
        response_format=ResponseFormat
    )
    # gettting the AI response
    res= response.choices[0].message.content

    # updating logs and messages
    logs.append({"role": "assistant", "content": res})
    messages.append({"role": "assistant", "content": res})

    # parsing the response
    res_json = json.loads(res)

    if(res_json["step"] == "THINKING"):
        continue

    if(res_json["step"] == "ANSWER"):
        print(f"Final Answer: {res_json['message']}")
        print(f"Logs: {logs}")
        break

    if(res_json["step"] == "RETRIEVING"):
        function_name = res_json["function"]
        city = res_json["city"]
        weather_info = available_functions[function_name](city)

        retrieval_message = {
            "role": "function",
            "name": function_name,
            "content": weather_info,
        }
        logs.append(retrieval_message)
        messages.append(retrieval_message)
