# 🤖 AI FAQ Chatbot

## 📌 Project Overview

The AI FAQ Chatbot is a simple chatbot developed using **Python**, **Streamlit**, and **Natural Language Processing (NLP)**. It answers frequently asked questions related to Artificial Intelligence by matching the user's query with a predefined FAQ dataset using **TF-IDF Vectorization** and **Cosine Similarity**.

---

## 🚀 Features

- User-friendly Streamlit interface
- Answers AI-related frequently asked questions
- NLP preprocessing using NLTK
- TF-IDF Vectorization for text representation
- Cosine Similarity for question matching
- Returns an appropriate response when no matching question is found

---

## 🛠️ Technologies Used

- Python
- Streamlit
- NLTK
- Scikit-learn
- JSON

---

## 📂 Project Structure

```
AI_FAQ_Chatbot/
│── app.py
│── faq.json
│── requirements.txt
│── README.md
```

---

## ⚙️ Installation

1. Clone or download the project.

2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
streamlit run app.py
```

---

## 💬 Sample Questions

- What is Artificial Intelligence?
- What is Machine Learning?
- What is Python?
- What is NLP?

If the question is not available in the FAQ dataset (for example, "What is Java?"), the chatbot displays:

```
Sorry! I couldn't find the answer.
```

---

## 📸 Output

The chatbot provides answers through a simple Streamlit web interface by comparing the user's question with the stored FAQ dataset.

---

## 🔮 Future Enhancements

- Add more FAQ questions
- Improve chatbot UI
- Add voice input support
- Integrate with advanced NLP models

---

## 👨‍💻 Author

**Rishith Raj**

Developed as part of the **CodeAlpha Artificial Intelligence Internship**.