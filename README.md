# Rule-Based Chatbot (CodeBuddy)

A conversational command-line chatbot built with pattern-matching rules.
It recognises what the user wants using keyword mapping and regular expressions,
and replies from a set of predefined responses.

## Features

- Intent recognition using keyword mapping (regex patterns)
- Supports multiple conversation topics:
  - Programming help
  - Career and interview tips
  - Learning resources
  - Jokes
  - Greetings, help, thanks and goodbye
- Fallback responses when the bot does not understand
- Remembers the user's name (e.g. "my name is Tanuja")
- Input cleaning (lowercase, punctuation removal)

## How It Works

1. The user's message is cleaned (lowercased, punctuation removed).
2. Each topic has a list of regex keyword patterns.
3. The bot counts how many patterns match for each topic and picks the best one.
4. A random reply from that topic is returned.
5. If nothing matches, a fallback response is used.

## How to Run

1. Install Python 3.8 or higher.
2. Open a terminal in this folder.
3. Run:

```
python chatbot.py
```

4. Type a message and press Enter. Type `bye` to exit.

## Example

```
Bot: Hi! I'm CodeBuddy. Ask me about programming, careers, learning, or a joke.
You: hello
Bot: Hey! Ask me about programming, careers, or ask for a joke.
You: tell me a joke
Bot: Why do programmers prefer dark mode? Because light attracts bugs!
You: what is the weather
Bot: I can't answer that yet. Type 'help' to see what I can do.
```

## Tech Stack

- Python 3
- Regex (`re` module)
- Basic NLP concepts: text cleaning, keyword matching, intent recognition

## Limitations and Future Improvements

- Rule-based, so it cannot understand meaning or learn from conversations
- Possible upgrades: spelling correction, more topics, or a machine learning
  intent classifier