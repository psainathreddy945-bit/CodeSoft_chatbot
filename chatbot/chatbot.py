from datetime import datetime
try:
    import nlp_ml
    NLP_AVAILABLE = True
except Exception:
    nlp_ml = None
    NLP_AVAILABLE = False


# Welcome Message
def welcome():
    print("=" * 50)
    print("        🤖 AI RULE-BASED CHATBOT")
    print("=" * 50)
    print("Type 'help' to see available commands.")
    print("Type 'bye' to exit.\n")

# Help Menu
def help_menu():
    print("\nAvailable Commands:")
    print("- hi / hello")
    print("- how are you")
    print("- what is your name")
    print("- my name is <your name>")
    print("- date")
    print("- time")
    print("- python")
    print("- ai")
    print("- calculator")
    print("- joke")
    print("- motivate me")
    print("- thanks")
    print("- help")
    print("- bye\n")
    print("- ml demo")
    print("- predict <text>\n")

# Calculator
def calculator():
    print("\nSimple Calculator")

    try:
        num1 = float(input("Enter First Number: "))
        operator = input("Enter Operator (+, -, *, /): ")
        num2 = float(input("Enter Second Number: "))

        if operator == "+":
            print("Result =", num1 + num2)

        elif operator == "-":
            print("Result =", num1 - num2)

        elif operator == "*":
            print("Result =", num1 * num2)

        elif operator == "/":
            if num2 != 0:
                print("Result =", num1 / num2)
            else:
                print("Cannot divide by zero.")

        else:
            print("Invalid Operator!")

    except ValueError:
        print("Invalid Input!")

# Chatbot
def chatbot():

    username = ""

    while True:

        user = input("\nYou: ").lower().strip()

        if user in ["hi", "hello", "hey"]:
            print("Bot: Hello! Welcome.")

        elif user == "how are you":
            if username:
                print(f"Bot: I am fine, {username}. Thanks for asking!")
            else:
                print("Bot: I am fine. Thanks for asking!")

        elif user == "what is your name":
            print("Bot: My name is AI Rule-Based ChatBot.")

        elif user.startswith("my name is"):
            username = user.replace("my name is", "").strip().title()
            print(f"Bot: Nice to meet you, {username}!")

        elif user == "date":
            print("Bot:", datetime.now().strftime("%d-%m-%Y"))

        elif user == "time":
            print("Bot:", datetime.now().strftime("%H:%M:%S"))

        elif user == "python":
            print("Bot: Python is a popular programming language used for AI, Data Science and Web Development.")

        elif user == "ai":
            print("Bot: AI stands for Artificial Intelligence.")
            print("Bot: It enables computers to perform tasks that normally require human intelligence.")

        elif user == "calculator":
            calculator()

        elif user == "joke":
            print("Bot: Why do programmers love Python?")
            print("Bot: Because it's easy to understand! 😄")

        elif user == "motivate me":
            print("Bot: Success comes from consistent learning and practice.")

        elif user in ["thanks", "thank you"]:
            print("Bot: You're welcome!")

        elif user == "help":
            help_menu()

        elif user in ["bye", "exit", "quit"]:
            print("Bot: Thank you for chatting with me.")
            print("Bot: Goodbye! 👋")
            break

        elif user == "ml demo":
            if not NLP_AVAILABLE:
                print("Bot: NLP/ML dependencies not available. See requirements.txt and install packages.")
            else:
                sample_texts = [
                    "hello",
                    "hi there",
                    "goodbye",
                    "see you later",
                    "I need help",
                    "can you assist me"
                ]
                sample_labels = ["greeting", "greeting", "farewell", "farewell", "request", "request"]
                try:
                    model_path = nlp_ml.train_model(sample_texts, sample_labels)
                    print(f"Bot: Trained demo model and saved to {model_path}")
                except Exception as e:
                    print("Bot: Training failed:", e)

        elif user.startswith("predict "):
            text = user.replace("predict ", "", 1).strip()
            if not text:
                print("Bot: Please provide text to predict. Usage: predict <text>")
            elif not NLP_AVAILABLE:
                print("Bot: NLP/ML dependencies not available. See requirements.txt and install packages.")
            else:
                try:
                    preds = nlp_ml.predict(text)
                    print(f"Bot: Prediction: {preds[0]}")
                except Exception as e:
                    print("Bot: Prediction failed:", e)

        else:
            print("Bot: Sorry, I didn't understand that.")
            print("Bot: Type 'help' to see available commands.")


# Main Program
if __name__ == '__main__':
    welcome()
    chatbot()
