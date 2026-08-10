# 🤖 LLM Starter

A simple and beginner-friendly Python project for interacting with a Large Language Model (LLM) using Groq and LangChain.

This project is designed to help you quickly understand how to connect to an LLM, send a prompt, and receive a response in a minimal setup.

---

## ✨ What This Project Does

This project demonstrates how to:

- connect to a Groq-powered LLM
- load your API key from an environment file
- send a prompt to the model
- print the model's response

It is a great starting point for anyone learning AI integration with Python.

---

## 🛠️ Technologies Used

- Python
- Groq
- LangChain
- dotenv
- OS environment variables

---

## 📚 Libraries Used

This project uses the following Python libraries:

- `langchain_groq` - for connecting Python code to Groq-hosted LLMs
- `python-dotenv` - for loading environment variables from a `.env` file
- `langchain` - for chat model integration and LLM workflows

---

## 📁 Project Files

- `llm.py` - contains the main code to connect to the model and send a prompt
- `models.py` - demonstrates JSON serialization and basic Python data handling

---

## �️ Project Diagram

A visual diagram of the project flow is included below:

![Project Flow](Graph.jpg)

This image helps illustrate:

- how the Python app connects to the LLM
- how the API key is loaded from the environment
- how the prompt is sent and the response is returned

You can open the image to better understand the architecture and flow of the project.

---

## �🚀 How to Start the Project

### 1. Clone the repository

```bash
git clone https://github.com/badrmohamed23/ai-chat-starter.git
cd ai-chat-starter
```

### 2. Install dependencies

Make sure you have Python installed, then install the required packages:

```bash
pip install langchain langchain-groq python-dotenv
```

### 3. Create a `.env` file

Create a file named `.env` in the project folder and add your Groq API key:

```env
api_key=your_groq_api_key_here
```

### 4. Run the project

```bash
python llm.py
```

You should see the AI's response printed in the terminal.

---

## 🔧 Example Output

When you run the program, it will send a prompt such as:

```text
What is the capital of France?
```

And print the model response.

---

## 💡 Notes

- Keep your API key private and never upload it to GitHub.
- If you are using a real project, consider adding a `.gitignore` file to ignore `.env`.
- This project is intentionally simple and beginner-friendly.

---

## 📌 Future Improvements

You can extend this project by:

- adding a chatbot interface
- supporting multiple prompts
- building a web app around the LLM
- adding error handling and user input

---

## 👨‍💻 Author

Built as a simple starter project for learning LLM integration in Python.
