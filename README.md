# Gemini Chat

A small command-line chatbot written in Python. It asks for your name, then sends each question you type to Google's Gemini API and prints the reply. Type `quit` to leave.

I built it as my first project for learning to call an LLM API from Python.

## Features

- Greets you by name and keeps the chat going until you say goodbye
- Varies the follow-up prompt ("What else?", "Fire away!", and so on) so it feels less repetitive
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
python main.py
```

Example session (replies shortened):

```
Hi there, what's your name? Sam
Hi Sam, having a good day? ✨ >>> Yes, thanks. Tell me a fun fact.
[Gemini's reply]
Fire away, Sam! 🔥 >>> quit
👋 Bye, Sam!
```

## How it works

- `main()` asks for your name, then loops: send the question, print the reply, ask for the next one.
- `request()` picks a random follow-up phrase and reads your input.
- `response()` loads the key from `.env`, creates a Gemini client and returns the model's answer.

The model name is set inside `response()`. Google retires and renames models regularly, so if you get a "model not found" error, check the current list in the Gemini API docs and update it.

## Notes

- Each question is sent on its own. The chat does not remember earlier turns.
- On the free tier, Google may use what you send to improve its products. Do not enter personal, confidential or work-related information.
- API usage is subject to Google's rate limits and terms.

## Ideas for next steps

- Keep the conversation history so the model remembers the chat
- Create the client once, not on every question
- Handle API errors (bad key, no internet, rate limit) with a friendly message
- Add a system instruction to give the bot a role

## Status

A learning project, not production code.