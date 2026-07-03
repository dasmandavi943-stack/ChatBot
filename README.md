# 🤖 Groq QnA Bot

A simple AI chatbot built using **Streamlit** and the **Groq API**. The chatbot maintains conversation history, supports multi-turn conversations, and allows users to clear the chat at any time.

---

## 🚀 Features

- 💬 Interactive chat interface using Streamlit
- 🤖 AI responses powered by Groq
- 🧠 Maintains chat history during the session
- 🗑️ Clear chat with one click
- 🔒 Uses environment variables for API key security

---

## 📂 Project Structure

```
project/
│── app.py          # Main Streamlit application
│── README.md       # Project documentation
```

---

## 🛠️ Requirements

- Python 3.9+
- Streamlit
- Groq Python SDK

Install dependencies:

```bash
pip install streamlit groq
```

---

## 🔑 Setup API Key

### Windows (Command Prompt)

```cmd
set GROQ_API_KEY=your_api_key_here
```

### Windows (PowerShell)

```powershell
$env:GROQ_API_KEY="your_api_key_here"
```

### Linux / macOS

```bash
export GROQ_API_KEY="your_api_key_here"
```

---

## ▶️ Run the Application

Start the Streamlit app:

```bash
streamlit run app.py
```

The application will open in your browser at:

```
http://localhost:8501
```

---

## 📌 How It Works

1. User enters a question in the chat input.
2. The message is stored in the session history.
3. The conversation history is sent to the Groq API.
4. The AI generates a response.
5. The response is displayed and saved in the chat history.
6. Users can clear the conversation using the **Clear Chat** button.

---

## 🧠 Model Used

```python
openai/gpt-oss-120b
```

You can replace it with any Groq-supported model if desired.

---

## 📦 Main Libraries

- **Streamlit** – Web application framework
- **Groq** – LLM API client
- **os** – Access environment variables

---

## 🔒 Security

Never hardcode your API key in your source code.

Use:

```python
api_key = os.getenv("GROQ_API_KEY")
```

instead of:

```python
api_key = "your_api_key"
```

---

## 📸 Application Workflow

```
User
   │
   ▼
Streamlit Chat Interface
   │
   ▼
Session History
   │
   ▼
Groq API
   │
   ▼
AI Response
   │
   ▼
Display in Streamlit
```

---
## ❤️ Made with Love

Made with ❤️ by **Mandavi Das** using **Python**, **Streamlit**, and the **Groq API**.

Happy Coding! 🚀
