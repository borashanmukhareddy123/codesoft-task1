# Rule-Based Chatbot

This is a simple chatbot that uses predefined rules to respond to user input.

## How it works

- The bot checks input against a set of regular expression patterns.
- If a pattern matches, the bot selects a response for that intent.
- If no pattern matches, the bot returns a fallback response.

## Run

```bash
python chatbot.py
```

## Sample intents

- Greeting: hi, hello, hey
- Farewell: bye, goodbye, see you
- Thanks: thanks, thank you
- Weather: weather, rain, sunny
