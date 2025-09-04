Here’s a clean README.md for your project IntelliChat – Adaptive Conversation Bot 👇

# IntelliChat – Adaptive Conversation Bot

IntelliChat is an **AI-powered conversational bot** that adapts dynamically to user inputs with different personality modes.  
It detects **intent from natural language**, applies context-based responses, and provides useful tools like conversation stats and history saving.

---

## 🚀 Features

- **Intent Detection** – Understands greetings, questions, compliments, help requests, and farewells.  
- **Adaptive Personalities** – Switch between:
  - 🟢 Friendly  
  - 🔵 Professional  
  - 🎨 Creative  
  - 🟡 Helpful  
- **Conversation Logging** – Stores user interactions in JSON format.  
- **Session Stats** – Provides number of messages, intents covered, personalities used, and duration.  
- **Command Support** – Interactive CLI with custom commands.  

---

## 📦 Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/intellichat---Adaptive-Conversation-Bot.git
   cd intellichat


Make sure you have Python 3.7+ installed.

Install required dependencies (standard library only, no external packages needed).

▶️ Usage

Run the bot:

python intellichat.py

Available Commands

/personality <mode> → Change personality (friendly, professional, creative, helpful)

/stats → View conversation statistics

/save → Save conversation history (conversation_log.json)

/help → Show available commands

/quit → Exit the bot

📊 Example Interaction
[Friendly] You: hello
[Friendly] IntelliChat: Hi! What would you like to talk about?

/personality professional
System: Personality changed to professional mode

[Professional] You: can you help me?
[Professional] IntelliChat: I'd be happy to help you understand that better.

🛠 Project Structure
intellichat/
├── intellichat.py       # Main bot script
├── conversation_log.json # Example saved conversations
└── README.md            # Project documentation

📈 Future Enhancements

Add voice input/output support

Integration with messaging apps (WhatsApp, Telegram, Discord)

Context memory for long-term conversations

Custom personality builder

🤝 Contributing

Contributions are welcome! Feel free to fork the repo, open issues, and submit PRs.

📜 License

This project is licensed under the MIT License – free to use and modify.
