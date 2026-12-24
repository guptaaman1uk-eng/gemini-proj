
from google import genai
import os
from dotenv import load_dotenv
import random

def main():
    name = input("Hi there, what's your name? ")
    req = input(f"Hi {name}, having a good day? ✨ >>>")
    
    i=0
    while True:
        res = response(req)
        print (res.text)
        req = request(name)
        if req.strip().lower() in ("bye", "exit", "end", "quit"):
            print(f"👋 Bye, {name}!")
            break

def request(user):
    follow_ups = [
    "What else, {name}? 🤔 ",
    "Anything else on your mind, {name}? 💭 ",
    "Go on, {name}, ask me something 😄 ",
    "What's next, {name}? 🚀 ",
    "I'm all ears, {name} 👂 ",
    "Got another one for me, {name}? ✨ ",
    "Fire away, {name}! 🔥 ",
    "What shall we explore now, {name}? 🧭 "
    ]

    return input(f"{random.choice(follow_ups).format(name = user)}>>> ")

def response(req):
    load_dotenv()
    api_key = os.getenv("api_key") 

    client_obj = genai.Client(api_key =  api_key)

    return client_obj.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = req
    )

if __name__ == '__main__':
    main()