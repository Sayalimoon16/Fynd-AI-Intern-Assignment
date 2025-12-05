import streamlit as st
import pandas as pd
import time
import uuid
from pathlib import Path

DATA_FILE = Path('data/submissions.csv')
DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

st.set_page_config(page_title='User Dashboard')
st.title('User Dashboard — Submit a Review')

rating = st.selectbox('Rating', [1,2,3,4,5])
review = st.text_area('Write your review', height=200)

# Placeholder LLM wrapper. Replace with your implementation.
def call_llm_for_user(review_text):
    # Example prompt: short thank-you reply and short summary
    prompt = f"You are a polite assistant. Given this review:\n{review_text}\nRespond with a 1-2 sentence thank-you and a short 1-line summary."
    # Replace with your LLM call
    return "Thanks for your feedback — we will improve. Summary: customer reports slow service."

def write_row(row):
    if DATA_FILE.exists():
        df = pd.read_csv(DATA_FILE)
        df = pd.concat([df, pd.DataFrame([row])], ignore_index=True)
    else:
        df = pd.DataFrame([row])
    df.to_csv(DATA_FILE, index=False)

if st.button('Submit'):
    if not review.strip():
        st.error('Please write a short review before submitting')
    else:
        ai_resp = call_llm_for_user(review)
        row = {
            'id': str(uuid.uuid4()),
            'timestamp': time.time(),
            'rating': rating,
            'review': review,
            'ai_response': ai_resp,
            'ai_summary': '',
            'ai_actions': ''
        }
        write_row(row)
        st.success('Submitted!')
        st.write('AI response:')
        st.write(ai_resp)
