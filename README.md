# 🤖 AI Rule-Based Chatbot

A simple **AI Rule-Based Chatbot** built with **Python** that can respond to user queries, perform basic calculations, tell jokes, display the current date and time, and demonstrate a basic NLP/ML text classification workflow.

This project is beginner-friendly and introduces concepts such as rule-based conversation, command handling, and basic machine learning integration.

---

## 🚀 Features

- 👋 Greets users and responds to common conversations
- 📅 Displays the current date
- ⏰ Displays the current time
- 🧮 Built-in calculator
- 😂 Tells programming jokes
- 💡 Provides motivational messages
- 🐍 Answers basic Python-related questions
- 🤖 Answers AI-related questions
- 🧠 Stores the user's name during the conversation
- 📖 Help menu with available commands
- 📊 Basic NLP/ML demo for text classification
- 🔍 Predicts text categories using a trained model
- ❌ Handles invalid commands gracefully

---

## 🛠️ Technologies Used

- Python 3
- datetime
- scikit-learn (for NLP/ML module)
- pandas
- nltk
- joblib

---

## 📂 Project Structure

```
AI-Rule-Based-Chatbot/
│
├── chatbot.py
├── nlp_ml.py
├── requirements.txt
├── README.md
└── saved_model.pkl (generated after training)
```

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/AI-Rule-Based-Chatbot.git
```

### 2. Navigate to the project folder

```bash
cd AI-Rule-Based-Chatbot
```

### 3. Install the required packages

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install scikit-learn pandas nltk joblib
```

---

## ▶️ How to Run

Run the chatbot using:

```bash
python chatbot.py
```

---

## 💬 Available Commands

| Command | Description |
|----------|-------------|
| hi / hello / hey | Greeting |
| how are you | Bot responds |
| what is your name | Bot introduces itself |
| my name is `<name>` | Stores your name |
| date | Shows today's date |
| time | Shows current time |
| python | Information about Python |
| ai | Information about Artificial Intelligence |
| calculator | Opens a simple calculator |
| joke | Tells a programming joke |
| motivate me | Displays a motivational message |
| thanks | Responds politely |
| help | Displays all available commands |
| ml demo | Trains a sample NLP model |
| predict `<text>` | Predicts the category of input text |
| bye | Exits the chatbot |

---

## 🧠 NLP/ML Features

The chatbot includes a simple Natural Language Processing (NLP) demonstration.

### `ml demo`

- Creates a small sample dataset.
- Trains a text classification model.
- Saves the trained model.

Example:

```
You: ml demo

Bot: Trained demo model and saved to saved_model.pkl
```

### `predict <text>`

Predicts the category of user input using the trained model.

Example:

```
You: predict hello

Bot: Prediction: greeting
```

---

## 📸 Example Conversation

```
==================================================
        🤖 AI RULE-BASED CHATBOT
==================================================

You: hi

Bot: Hello! Welcome.

You: my name is John

Bot: Nice to meet you, John!

You: how are you

Bot: I am fine, John. Thanks for asking!

You: joke

Bot: Why do programmers love Python?
Bot: Because it's easy to understand! 😄

You: bye

Bot: Thank you for chatting with me.
Bot: Goodbye! 👋
```

---

## 📈 Future Improvements

- GUI using Tkinter or PyQt
- Voice recognition
- Text-to-speech responses
- Weather information
- Wikipedia search
- OpenAI API integration
- Chat history storage
- Database support
- More NLP intents
- Sentiment analysis

---

## 🎯 Learning Outcomes

This project helps you understand:

- Rule-Based Chatbots
- Conditional Statements
- Functions in Python
- Exception Handling
- User Input Processing
- Natural Language Processing (NLP)
- Text Classification
- Machine Learning Basics
- Model Training and Prediction

---

## 📄 Requirements

Example `requirements.txt`

```
scikit-learn>=1.0
joblib
nltk
pandas
```

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

---

## 📜 License

This project is licensed under the **MIT License**.

---

## ⭐ Support

If you found this project useful, please consider giving it a **⭐ Star** on GitHub.
