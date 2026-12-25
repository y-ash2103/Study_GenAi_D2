
# 🤖 YASH AI – Personal AI Information Assistant

<p align="center">
  <b>A personalized AI chatbot designed to understand and answer questions about Yashveer Bawne.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue?logo=python" />
  <img src="https://img.shields.io/badge/AI-Groq-orange" />
  <img src="https://img.shields.io/badge/LLM-GPT--OSS--20B-purple" />
  <img src="https://img.shields.io/badge/Status-Development-yellow" />
</p>

## 📌 Overview

**YASH AI** is a personalized AI-powered chatbot developed using Python and Groq API. It acts as a personal information assistant that answers questions about Yashveer Bawne using a predefined personal knowledge base.

Unlike a general-purpose chatbot, YASH AI is designed with a specific personality, communication style, and knowledge context to provide relevant, personalized responses.

The chatbot communicates in natural **Hinglish (Hindi + English)** with a friendly, polite, gentle, and slightly humorous personality.

## ✨ Key Features

- 🧠 **Personalized Knowledge Base:** Answers questions using stored personal information.
- 💬 **Hinglish Communication:** Communicates naturally in Hindi and English.
- 🎭 **Custom AI Persona:** Maintains a friendly, polite, and slightly humorous personality.
- 🎯 **Context-Aware Responses:** Provides answers relevant to the user's personal and professional background.
- 🛡️ **Hallucination Control:** Instructed not to fabricate personal information.
- 🔐 **Secure API Configuration:** Uses environment variables to manage API credentials.
- ⚡ **Interactive CLI:** Provides a simple terminal-based chatbot interface.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Groq API | AI inference |
| OpenAI SDK | API integration |
| GPT-OSS-20B | Language model |
| python-dotenv | Environment variable management |

## 📂 Project Structure

```text
YASH_AI/
│
├── main.py             # Main chatbot application
├── README.md           # Project documentation
├── requirements.txt    # Python dependencies
├── .gitignore          # Git ignored files
└── .env                # API credentials (not committed)
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd YASH_AI
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from:

https://console.groq.com/keys

Make sure your Python code reads `GROQ_API_KEY` using `os.getenv()`.

### 5. Run the Application

```bash
python main.py
```

## 💬 Example Interaction

```text
Enter your question: Who is Yash?

YASH AI:
Yashveer Bawne, jise Yash bhi kehte hain,
currently MCA pursue kar rahe hain at Sage
University, Indore.

Unka interest AI, Machine Learning,
Data Science aur Python Development mein hai. 😊
```

```text
Enter your question: What is Yash's educational background?

YASH AI:
Yash ne IPS Institute se BCA complete kiya hai
with 82% marks in 2025.

Currently woh MCA ke 4th semester mein hain.
```

## 🧠 How It Works

1. Personal information is stored in a predefined knowledge base.
2. A custom AI persona is created using system instructions.
3. User questions are passed to the Groq API.
4. The selected language model processes the question with the supplied context.
5. The chatbot generates a personalized response in Hinglish.

## 🚀 Future Enhancements

- [ ] Retrieval-Augmented Generation (RAG).
- [ ] Vector database integration.
- [ ] Persistent conversation memory.
- [ ] PDF and document-based knowledge retrieval.
- [ ] Flask-based web interface.
- [ ] Voice-enabled interaction.
- [ ] Chat history management.
- [ ] Semantic search for personal information.
- [ ] Multi-document knowledge base.

## 🔒 Security and Privacy

- API credentials are stored in `.env`.
- Sensitive files are excluded using `.gitignore`.
- Personal information should not be exposed in public repositories.
- Never commit API keys or confidential credentials.

## 👨‍💻 Author

**Yashveer Bawne**

MCA Student | Python | Artificial Intelligence | Machine Learning

📍 Indore, Madhya Pradesh, India

## 📬 Connect With Me

- GitHub: [Your GitHub Profile](https://github.com/YOUR_USERNAME)
- LinkedIn: [Your LinkedIn Profile](https://linkedin.com/in/YOUR_USERNAME)

---

<p align="center">
  ⭐ If you find this project interesting, consider giving it a star!
</p>

<p align="center">
  Made with ❤️ by Yashveer Bawne
</p>
