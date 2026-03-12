# 🎬 MovieMatch — AI Movie Recommender

A content-based movie recommender built with TF-IDF and Cosine Similarity.

## How It Works
1. Each movie is described by its genres, cast, director, keywords and overview
2. TF-IDF converts these tags into numerical vectors (5000 features)
3. Cosine Similarity finds the most similar movies
4. Top 5 recommendations are returned instantly

## Tech Stack
- Python, Pandas, Scikit-learn
- Streamlit (frontend)
- TMDB 5000 Movie Dataset

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
