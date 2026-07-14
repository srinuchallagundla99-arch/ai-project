# Simple AI Chat Assistant (Python & Gemini)

A clean, modular, and interactive terminal-based AI Chat Assistant built in Python. This project utilizes the modern Google Gemini GenAI SDK to interact with the powerful `gemini-2.5-flash` model, featuring automatic stateful conversation memory, colorful terminal output, command actions, and graceful error handling.

This project was developed as part of the **Week 1 AI Internship Assignment**.

---

## Features

- **Stateful Conversation Memory**: Remembers previous questions and contexts within a chat session.
- **Robust Exception Handling**: Gracefully handles common network issues, API errors (such as expired or invalid API keys), and invalid user inputs.
- **Modular Design**: Separates the API interaction layer (`chatbot.py`) from the user-interface console application (`main.py`).
- **Secure Configuration**: Uses environment variables via a `.env` file to store credentials securely instead of hardcoding them.
- **Interactive Console Commands**:
  - `/help`: Lists available options.
  - `/clear`: Wipes conversation history and starts a fresh session.
  - `/exit` or `/quit`: Exits the application cleanly.

---

## Directory Structure

```text
simple-ai-chat-assistant/
│
├── chatbot.py           # Core logic containing API client and memory setup
├── main.py              # CLI loop, keyboard interrupt handling, and terminal graphics
├── requirements.txt     # Third-party dependencies
├── .env.example         # Template for setting up environment variables
├── .env                 # Local secrets file containing the Gemini API Key (Git-ignored)
└── .gitignore           # File listing untracked files to ignore in Git
```

---

## Installation & Setup

Follow these step-by-step instructions to set up the chat assistant locally:

### 1. Prerequisites
Ensure you have **Python 3.8+** installed on your system. You can verify your version by running:
```bash
python --version
```

### 2. Clone the Repository
Clone the repository to your local machine:
```bash
git clone https://github.com/srinuchallagundla99-arch/simple-ai-chat-assistant.git
cd simple-ai-chat-assistant
```

### 3. Create a Virtual Environment (Recommended)
It is recommended to run this in a virtual environment to prevent package version conflicts:

**On Windows:**
```powershell
python -m venv venv
venv\Scripts\activate
```

**On macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies
Install the required packages from `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 5. Setup Environment Variables
1. Duplicate the `.env.example` file and rename it to `.env`:
   ```bash
   cp .env.example .env
   ```
2. Open the `.env` file and replace `your_gemini_api_key_here` with your actual Google Gemini API key.
   ```env
   GEMINI_API_KEY=your_actual_api_key_here
   ```
   *If you do not have a Gemini API key, you can obtain one for free at [Google AI Studio](https://aistudio.google.com/).*

---

## How to Run the Project

With the virtual environment active and `.env` configured, execute:
```bash
python main.py
```

### Example Usage:
```text
=================================================================
           🚀 WELCOME TO THE SIMPLE AI CHAT ASSISTANT
                 Powered by Gemini 2.5 Flash
=================================================================
Commands: /help | /clear | /exit
-----------------------------------------------------------------

✓ Chatbot successfully initialized! Memory loaded.

You > Hi, my name is Alex!
AI > Hello Alex! How can I help you today?

You > What is my name?
AI > Your name is Alex.

You > /clear
ℹ Memory wiped. Conversation history has been reset.

You > What is my name?
AI > I don't know your name yet. Could you tell me what it is?

You > /exit
Exiting chat. Goodbye!
```

---

## Submission Checklist

- [x] Python application logic organized cleanly
- [x] Integrate with LLM API (Gemini API)
- [x] Active memory state across prompts
- [x] Graceful error and command handling
- [x] Secure API key via `.env` file
- [x] Complete documentation in `README.md`
- [x] Dependency tracking via `requirements.txt`
- [x] Configured `.gitignore` for secrets security
