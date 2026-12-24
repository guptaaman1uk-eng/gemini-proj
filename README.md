# Gemini Chat

A small command-line chatbot written in Python. It asks for your name, then chats with Google's Gemini API, remembering what was said earlier in the conversation. Type `quit` to leave.

I built it as my first project for learning to call an LLM API from Python.

## Features

- Greets you by name, and the bot knows your name for the whole chat
- Remembers the conversation, so follow-up questions work ("explain that more simply")
- Uses a system instruction to give the bot a consistent, friendly, concise style
- Varies the follow-up prompt ("What else?", "Fire away!", and so on) so it feels less repetitive
- Shows friendly messages for common API problems: a bad key, a wrong model name, rate limits and server errors
- Exits cleanly when you type `bye`, `exit`, `end` or `quit`
- Keeps the API key out of the code by reading it from a `.env` file

## Requirements

- Python 3.10 or newer
- A Gemini API key (free tier available from Google AI Studio)

## Setup

1. Clone the repo and move into the folder:

   ```
   git clone https://github.com/YOUR-USERNAME/YOUR-REPO.git
   cd YOUR-REPO
   ```

2. Create and activate a virtual environment (PowerShell):

   ```
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   On macOS or Linux, activate with `source .venv/bin/activate`.

3. Install the dependencies:

   ```
   python -m pip install -r requirements.txt
   ```

4. Create a file named `.env` in the project folder and add your key. No spaces around `=`, and no quotes:

   ```
   api_key=your-gemini-key-here
   ```

   The name on the left must match what the code reads. The `.env` file is listed in `.gitignore`, so it is never committed.

## Run

```
python gemini.py
```

Example session (replies shortened):

```
Hi there, what's your name? Sam
Hi Sam, having a good day? ✨ >>> My favourite colour is green.
[Gemini's reply]
Fire away, Sam! 🔥 >>> What's my favourite colour?
[Gemini's reply, which remembers the earlier message]
What's next, Sam? 🚀 >>> quit
👋 Bye, Sam!
```

## How it works

- `main()` loads the key from `.env`, creates one Gemini client and one chat, then loops: send the question, print the reply, ask for the next one.
- The chat object keeps the conversation history and resends it with each message. The API itself has no memory.
- A system instruction, plus your name, is set when the chat is created.
- `request()` picks a random follow-up phrase and reads your input.
- `response()` sends the message and handles API errors.

The model name and the system instruction are constants at the top of the script. Google retires and renames models regularly, so if you get a "model not found" error, check the current list in the Gemini API docs and update `MODEL`.

## Notes

- Your name is sent to Google as part of the system instruction.
- On the free tier, Google may use what you send to improve its products. Do not enter personal, confidential or work-related information.
- The whole history is resent on every turn, so very long chats use more tokens and will eventually reach the model's limit.
- API usage is subject to Google's rate limits and terms.

## Ideas for next steps

- Trim or summarise old turns in long chats
- Retry automatically after a rate-limit error
- Save conversations to a file
- Read text from a file and summarise it (the next project)

## Status

A learning project, not production code.