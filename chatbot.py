"""Rule-based chatbot using keyword mapping and regex pattern matching."""

import random
import re

INTENTS = {
    "greeting": {
        "patterns": [r"\bhi\b", r"\bhello\b", r"\bhey\b", r"good (morning|afternoon|evening)"],
        "responses": [
            "Hello! How can I help you today?",
            "Hi there! What would you like to talk about?",
            "Hey! Ask me about programming, careers, or ask for a joke.",
        ],
    },
    "programming": {
        "patterns": [r"\bpython\b", r"\bjava\b", r"\bcod(e|ing)\b", r"\bprogram(ming)?\b",
                     r"\bbug\b", r"\balgorithm\b", r"\bdebug"],
        "responses": [
            "Practice daily. Even 1 small problem a day builds strong coding skills.",
            "For bugs: read the error message, print variables, and test small parts one by one.",
            "Python is great for AI, while Java is strong for backend and enterprise apps.",
        ],
    },
    "career": {
        "patterns": [r"\bjob\b", r"\bcareer\b", r"\binterview\b", r"\bresume\b",
                     r"\binternship\b", r"\bfresher\b", r"\bportfolio\b"],
        "responses": [
            "Build 2-3 solid projects, put them on GitHub, and explain them clearly.",
            "For interviews: revise basics (DSA, OOP, DBMS) and practice speaking about your projects.",
            "Keep your resume to one page and focus on projects and skills.",
        ],
    },
    "learning": {
        "patterns": [r"\blearn(ing)?\b", r"\bcourse(s)?\b", r"\bstudy\b", r"\bresources?\b",
                     r"\btutorial\b", r"\bmachine learning\b", r"\bai\b"],
        "responses": [
            "Start with Python basics, then NumPy, then simple machine learning models.",
            "Free resources: YouTube tutorials, Kaggle Learn, and official documentation.",
            "Learn by building. Pick a small project and look things up as you go.",
        ],
    },
    "joke": {
        "patterns": [r"\bjoke\b", r"\bfunny\b", r"\blaugh\b", r"\bmake me smile\b"],
        "responses": [
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "I told my computer I needed a break, and it froze.",
            "Why did the developer go broke? Because he used up all his cache.",
        ],
    },
    "help": {
        "patterns": [r"\bhelp\b", r"\bwhat can you do\b", r"\bfeatures?\b", r"\bsupport\b"],
        "responses": [
            "I can chat about programming, careers, and learning resources, or tell a joke. Type 'bye' to exit.",
        ],
    },
    "thanks": {
        "patterns": [r"\bthanks?\b", r"\bthank you\b", r"\bappreciate\b"],
        "responses": ["You're welcome!", "Happy to help!", "Anytime!"],
    },
    "goodbye": {
        "patterns": [r"\bbye\b", r"\bgoodbye\b", r"\bsee you\b", r"\bexit\b", r"\bquit\b"],
        "responses": ["Goodbye! Have a great day!", "Bye! Keep coding!"],
    },
}

FALLBACKS = [
    "Sorry, I didn't understand that. Could you rephrase?",
    "Hmm, I'm not sure about that. Try asking about programming, careers, or jokes.",
    "I can't answer that yet. Type 'help' to see what I can do.",
]


def clean(text):
    """Lowercase and strip extra punctuation/spaces."""
    text = text.lower().strip()
    return re.sub(r"[^\w\s']", " ", text)


def detect_intent(text):
    """Return the intent with the most pattern matches, or None."""
    text = clean(text)
    best_intent, best_score = None, 0
    for intent, data in INTENTS.items():
        score = sum(1 for p in data["patterns"] if re.search(p, text))
        if score > best_score:
            best_intent, best_score = intent, score
    return best_intent


def extract_name(text):
    """Pick up the user's name from phrases like 'my name is Tanuja'."""
    match = re.search(r"(?:my name is|i am|i'm)\s+([a-zA-Z]+)", text, re.IGNORECASE)
    return match.group(1).capitalize() if match else None


def get_response(user_input, state):
    name = extract_name(user_input)
    if name:
        state["name"] = name
        return f"Nice to meet you, {name}! How can I help?"

    intent = detect_intent(user_input)
    if intent is None:
        return random.choice(FALLBACKS)

    reply = random.choice(INTENTS[intent]["responses"])
    if intent == "greeting" and state.get("name"):
        reply = f"Hello again, {state['name']}! " + reply
    return reply


def main():
    state = {}
    print("Bot: Hi! I'm CodeBuddy. Ask me about programming, careers, learning, or a joke. (type 'bye' to exit)")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            print("Bot: Please type something.")
            continue

        print("Bot:", get_response(user_input, state))

        if detect_intent(user_input) == "goodbye":
            break


if __name__ == "__main__":
    main()