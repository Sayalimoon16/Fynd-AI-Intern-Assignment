import streamlit as st
import pandas as pd
from pathlib import Path
import time

DATA_FILE = Path('data/submissions.csv')

st.set_page_config(page_title='Admin Dashboard')
st.title('Admin Dashboard — Reviews')

if not DATA_FILE.exists():
    st.info('No submissions yet. Use the User Dashboard to submit a review.')
else:
    df = pd.read_csv(DATA_FILE)
    st.write('Total submissions:', len(df))
    if 'rating' in df.columns:
        rating_filter = st.multiselect('Filter by rating', options=sorted(df['rating'].unique().tolist()), default=None)
        if rating_filter:
            df = df[df['rating'].isin(rating_filter)]

    st.dataframe(df[['timestamp','id','rating','review','ai_response','ai_summary','ai_actions']].sort_values('timestamp', ascending=False))

    st.markdown('---')
    st.subheader('Simple analytics')
    if 'rating' in df.columns:
        st.bar_chart(df['rating'].value_counts().sort_index())
