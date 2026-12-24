
from google import genai
import os
from dotenv import load_dotenv
import random
import sys
from google.genai import errors, types

MODEL = 'gemini-3.5-flash-lite'
SYSTEM_INSTRUCTION = (
    "You are a friendly, upbeat assistant. "
    "Keep answers short, under four sentences and use plain English."

)

def main():

    load_dotenv()
    api_key = os.getenv("api_key")
    client = genai.Client(api_key = api_key)



    name = input("Hi there, what's your name? ")
    
    chat = client.chats.create(
        model = MODEL,
        config = types.GenerateContentConfig(system_instruction = SYSTEM_INSTRUCTION + f"The user's name is {name}")
        )


    req = input(f"Hi {name}, having a good day? ✨ >>>")

    while True:
        res = response(req, chat)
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

def response(req, chat_his):
    try:
        return chat_his.send_message(req)

    except errors.ClientError as e:
        if e.code in (400, 401, 403):
            sys.exit("Check the API key on the .env file and try again later- Have a good day!")
        elif e.code == 429:
            sys.exit("Your rate limit/quota needs replenishing- Until next time!")
        elif e.code ==  404:
            sys.exit("Bad model name- Please select the right model")
        else:
            print("Request problem")
    
    except errors.ServerError:
        print("There is a server problem, please try again shortly.")
    
    except Exception as e:
        sys.exit ("Internet is down- please bring back your internet")

if __name__ == '__main__':
    main()