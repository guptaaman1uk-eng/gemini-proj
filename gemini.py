from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("api_key") 

client_obj = genai.Client(api_key =  api_key)

name = input("Hi there, what's your name? ")
request = input(f"{name}, what else >>> ")

response = client_obj.models.generate_content(
    model = "gemini-3.5-flash-lite",
    contents = request
)

print(response.text)