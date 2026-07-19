import json
import streamlit as st
import nltk

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download NLTK data (only first time)
nltk.download('punkt')
nltk.download('stopwords')

# Load FAQ data
with open("faq.json", "r") as file:
    faqs = json.load(file)

questions = [faq["question"] for faq in faqs]
answers = [faq["answer"] for faq in faqs]

stemmer = PorterStemmer()
stop_words = set(stopwords.words("english"))

# Preprocess function
def preprocess(text):
    words = word_tokenize(text.lower())
    words = [
        stemmer.stem(word)
        for word in words
        if word.isalnum() and word not in stop_words
    ]
    return " ".join(words)

processed_questions = [preprocess(q) for q in questions]

vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(processed_questions)

# Find best answer
def get_answer(user_question):
    processed_input = preprocess(user_question)
    user_vector = vectorizer.transform([processed_input])

    similarity = cosine_similarity(user_vector, question_vectors)

    best_match = similarity.argmax()
    score = similarity[0][best_match]

    if score > 0.4:
        return answers[best_match]
    else:
        return "Sorry! I couldn't find an answer."

# Streamlit UI
st.title("🤖 AI FAQ Chatbot")
st.write("Ask me any AI-related question.")

user_input = st.text_input("Enter your question")

if st.button("Ask"):
    if user_input.strip():
        st.success(get_answer(user_input))
    else:
        st.warning("Please enter a question.")