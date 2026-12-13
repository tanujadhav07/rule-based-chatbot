
# Rule-Based Chatbot – CodeBuddy

CodeBuddy is a simple command-line chatbot developed using Python. It identifies user intents through predefined keywords and regular expression patterns and responds with predefined messages.

## Features

- Recognizes greetings and common conversational messages.
- Provides basic programming-related responses.
- Provides career and interview tips.
- Suggests learning resources.
- Tells predefined jokes.
- Extracts and remembers the user's name during the current session.
- Provides fallback responses for unrecognized messages.
- Supports conversation termination.

## How It Works

1. The chatbot receives user input.
2. The input is converted to lowercase and cleaned.
3. Regular expression patterns are checked against predefined intent categories.
4. The intent with the highest number of matching patterns is selected.
5. A response is randomly selected from the matching category.
6. If no intent matches, the chatbot returns a fallback response.

## Technologies Used

- Python 3
- `re` – Regular expression pattern matching.
- `random` – Random response selection.

## Project Structure

```text
rule-based-chatbot/
│
├── chatbot.py
├── README.md
└── .gitignore
```

## How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/tanujadhav07/rule-based-chatbot.git
   ```

2. Navigate to the project folder:

   ```bash
   cd rule-based-chatbot
   ```

3. Run the chatbot:

   ```bash
   python chatbot.py
   ```

4. Start chatting with CodeBuddy.

Type `bye` to end the conversation.

## Example Interaction

```text
Bot: Hi! I'm CodeBuddy.
You: hello
Bot: Hello! How can I help you today?

You: tell me a joke
Bot: Why do programmers prefer dark mode? Because light attracts bugs!

You: bye
Bot: Goodbye! Have a great day!
```

## Limitations

- Uses predefined rules instead of machine learning.
- Cannot understand context or complex sentences.
- Responses are limited to predefined categories.
- Does not retain information after the program closes.

## Future Improvements

- Add more conversation topics.
- Improve intent recognition.
- Add spelling correction.
- Integrate a machine-learning-based intent classifier.
- Develop a graphical user interface.
