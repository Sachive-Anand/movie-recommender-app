import warnings
warnings.filterwarnings('ignore')
import os
os.environ['PYTHONWARNINGS'] = 'ignore'

import streamlit as st
import pickle
import pandas as pd
import gdown

# ── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Outfit:wght@300;400;500;600&display=swap');

* { font-family: 'Outfit', sans-serif; }

.stApp {
    background-color: #0a0a0a;
    background-image:
        radial-gradient(ellipse at 20% 20%, rgba(220,38,38,0.08) 0%, transparent 60%),
        radial-gradient(ellipse at 80% 80%, rgba(220,38,38,0.05) 0%, transparent 60%);
}

.hero {
    text-align: center;
    padding: 60px 20px 40px;
    position: relative;
}

.hero-tag {
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 4px;
    color: #dc2626;
    text-transform: uppercase;
    margin-bottom: 16px;
}

.hero-title {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 80px;
    color: white;
    margin: 0;
    line-height: 1;
    letter-spacing: 3px;
}

.hero-title span { color: #dc2626; }

.hero-sub {
    font-size: 16px;
    color: rgba(255,255,255,0.45);
    margin-top: 16px;
    font-weight: 300;
    letter-spacing: 0.5px;
}

.divider {
    width: 60px;
    height: 3px;
    background: #dc2626;
    margin: 24px auto;
    border-radius: 2px;
}

.select-label {
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 3px;
    color: rgba(255,255,255,0.4);
    text-transform: uppercase;
    text-align: center;
    margin-bottom: 12px;
}

.movie-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 16px;
    padding: 28px 24px;
    text-align: center;
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}

.movie-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, #dc2626, #ef4444);
}

.movie-rank {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 48px;
    color: rgba(220,38,38,0.2);
    line-height: 1;
    margin-bottom: 8px;
}

.movie-title {
    font-size: 15px;
    font-weight: 600;
    color: white;
    margin-bottom: 10px;
    line-height: 1.4;
}

.movie-score {
    display: inline-block;
    background: rgba(220,38,38,0.15);
    border: 1px solid rgba(220,38,38,0.3);
    color: #f87171;
    font-size: 12px;
    font-weight: 600;
    padding: 4px 12px;
    border-radius: 20px;
    letter-spacing: 1px;
}

.result-header {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 36px;
    color: white;
    text-align: center;
    letter-spacing: 2px;
    margin: 40px 0 8px;
}

.result-sub {
    text-align: center;
    color: rgba(255,255,255,0.35);
    font-size: 13px;
    margin-bottom: 32px;
    letter-spacing: 1px;
}

.search-box {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 12px !important;
    color: white !important;
}

div[data-testid="stButton"] > button {
    background: #dc2626 !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 14px 40px !important;
    font-family: 'Bebas Neue', sans-serif !important;
    font-size: 20px !important;
    letter-spacing: 2px !important;
    width: 100% !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 20px rgba(220,38,38,0.3) !important;
}

div[data-testid="stButton"] > button:hover {
    background: #ef4444 !important;
    box-shadow: 0 8px 30px rgba(220,38,38,0.5) !important;
    transform: translateY(-2px) !important;
}

.stSelectbox > div > div {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 12px !important;
    color: white !important;
}

.stats-row {
    display: flex;
    justify-content: center;
    gap: 40px;
    margin: 20px 0 40px;
}

.stat-item {
    text-align: center;
}

.stat-number {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 32px;
    color: #dc2626;
}

.stat-label {
    font-size: 11px;
    color: rgba(255,255,255,0.35);
    letter-spacing: 2px;
    text-transform: uppercase;
}

label { color: rgba(255,255,255,0.5) !important; }
#MainMenu { visibility: hidden; }
footer    { visibility: hidden; }
header    { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# ── Load Data ─────────────────────────────────────────────────────────────────
@st.cache_resource
def load_data():
    # Load movies (small — stored in repo)
    movies = pickle.load(open('movies.pkl', 'rb'))

    # Load similarity (large — from Google Drive)
    sim_path = 'similarity.pkl'
    if not os.path.exists(sim_path):
        with st.spinner('⏳ Loading recommendation engine... (~30 secs)'):
            # ── PASTE YOUR GOOGLE DRIVE FILE ID BELOW ──────────────────────
            file_id = '1-Oi06TbVsKr22-nKvzk-UqvlRqNPPwCV'
            # ───────────────────────────────────────────────────────────────
            url = f'https://drive.google.com/uc?id={file_id}'
            gdown.download(url, sim_path, quiet=False)

    similarity = pickle.load(open(sim_path, 'rb'))
    return movies, similarity

movies, similarity = load_data()
movie_list = movies['title'].values


# ── Recommend Function ────────────────────────────────────────────────────────
def recommend(movie_title):
    idx       = movies[movies['title'] == movie_title].index[0]
    distances = sorted(list(enumerate(similarity[idx])),
                       reverse=True, key=lambda x: x[1])
    results = []
    for movie_idx, score in distances[1:6]:
        results.append({
            'title': movies.iloc[movie_idx]['title'],
            'score': round(score * 100, 1)
        })
    return results


# ── Hero Section ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <p class="hero-tag">AI Powered</p>
    <h1 class="hero-title">MOVIE<span>MATCH</span></h1>
    <div class="divider"></div>
    <p class="hero-sub">Discover your next favourite film using Machine Learning</p>
</div>
""", unsafe_allow_html=True)

# Stats row
st.markdown(f"""
<div class="stats-row">
    <div class="stat-item">
        <div class="stat-number">{len(movie_list):,}</div>
        <div class="stat-label">Movies</div>
    </div>
    <div class="stat-item">
        <div class="stat-number">5</div>
        <div class="stat-label">Recommendations</div>
    </div>
    <div class="stat-item">
        <div class="stat-number">TF-IDF</div>
        <div class="stat-label">Algorithm</div>
    </div>
    <div class="stat-item">
        <div class="stat-number">5K</div>
        <div class="stat-label">Features</div>
    </div>
</div>
""", unsafe_allow_html=True)


# ── Search Section ────────────────────────────────────────────────────────────
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.markdown('<p class="select-label">Select a movie you love</p>',
                unsafe_allow_html=True)
    selected_movie = st.selectbox(
        label='',
        options=sorted(movie_list),
        index=list(sorted(movie_list)).index('Avatar')
    )
    st.markdown('<br>', unsafe_allow_html=True)
    recommend_btn = st.button("🎬  GET RECOMMENDATIONS")


# ── Results Section ───────────────────────────────────────────────────────────
if recommend_btn:
    results = recommend(selected_movie)

    st.markdown(f"""
    <div class="result-header">YOUR WATCHLIST</div>
    <p class="result-sub">
        Because you loved &nbsp;
        <span style='color:#dc2626;font-weight:600'>
            {selected_movie}
        </span>
    </p>
    """, unsafe_allow_html=True)

    # Display 5 cards
    cols = st.columns(5)
    for i, (col, movie) in enumerate(zip(cols, results)):
        with col:
            st.markdown(f"""
            <div class="movie-card">
                <div class="movie-rank">0{i+1}</div>
                <div class="movie-title">{movie['title']}</div>
                <div class="movie-score">{movie['score']}% match</div>
            </div>
            """, unsafe_allow_html=True)


# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div style='text-align:center;color:rgba(255,255,255,0.2);
            font-size:12px;padding:10px;letter-spacing:1px'>
    BUILT WITH TF-IDF · COSINE SIMILARITY · STREAMLIT
</div>
""", unsafe_allow_html=True)
