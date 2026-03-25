import streamlit as st
import httpx
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# --- AI Recommender Engine & Mock Data ---
# Bundling core data for a truly self-contained, lightning-fast experience on Streamlit Cloud
MOVIES = [
    {"id": 1, "title": "Inception", "rating": 8.8, "overview": "A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O.", "poster": "https://image.tmdb.org/t/p/w500/9gk7adHYeDvHkCSEqAvQNLV5Uge.jpg", "genre": ["Action", "Sci-Fi", "Thriller"]},
    {"id": 2, "title": "Interstellar", "rating": 8.6, "overview": "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.", "poster": "https://image.tmdb.org/t/p/w500/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg", "genre": ["Adventure", "Drama", "Sci-Fi"]},
    {"id": 3, "title": "The Dark Knight", "rating": 9.0, "overview": "When the menace known as the Joker wreaks havoc and chaos on the people of Gotham, Batman must accept one of the greatest psychological and physical tests of his ability to fight injustice.", "poster": "https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haRef0WH.jpg", "genre": ["Action", "Crime", "Drama", "Thriller"]},
    {"id": 21, "title": "Dangal", "rating": 8.4, "overview": "Former wrestler Mahavir Singh Phogat and his two wrestler daughters struggle towards glory at the Commonwealth Games in the face of societal oppression.", "poster": "https://image.tmdb.org/t/p/w500/9PnbXp42Csh3I21T30A093XUuG7.jpg", "genre": ["Action", "Biography", "Drama"]},
    {"id": 22, "title": "3 Idiots", "rating": 8.4, "overview": "Two friends are searching for their long lost companion. They revisit their college days and recall the memories of their friend who inspired them to think differently.", "poster": "https://image.tmdb.org/t/p/w500/668qs96AnQr9979Yvuj8SAdS8Ur.jpg", "genre": ["Comedy", "Drama"]},
    {"id": 25, "title": "Andhadhun", "rating": 8.2, "overview": "A series of mysterious events change the life of a blind pianist, who must now report a crime that he should technically know nothing about.", "poster": "https://image.tmdb.org/t/p/w500/80W3Z6d8w8W9k4Pj3o6oP3p9P4.jpg", "genre": ["Crime", "Drama", "Music", "Thriller"]},
    {"id": 40, "title": "Spider-Man: Into the Spider-Verse", "rating": 8.4, "overview": "Teen Miles Morales becomes the Spider-Man of his universe, and must join with five spider-powered individuals from other dimensions to stop a threat for all realities.", "poster": "https://image.tmdb.org/t/p/w500/iiZZdoQBEYBv6id8su7ImL0oCbD.jpg", "genre": ["Action", "Adventure", "Animation", "Sci-Fi"]},
    {"id": 10, "title": "Parasite", "rating": 8.5, "overview": "Greed and class discrimination threaten the newly formed symbiotic relationship between the wealthy Park family and the destitute Kim clan.", "poster": "https://image.tmdb.org/t/p/w500/7IiTTgloJzvGI1TAYymCfbfl3vT.jpg", "genre": ["Comedy", "Thriller", "Drama"]},
    {"id": 39, "title": "Spirited Away", "rating": 8.6, "overview": "During her family's move to the suburbs, a sullen 10-year-old girl wanders into a world ruled by gods, witches, and spirits, and where humans are changed into beasts.", "poster": "https://image.tmdb.org/t/p/w500/39wmItIWsg5sZMyRUHLkHmI56B.jpg", "genre": ["Animation", "Family", "Fantasy"]},
]

@st.cache_resource
def get_recommender():
    class MovieRecommender:
        def __init__(self, movies):
            self.movies = movies
            self.vectorizer = TfidfVectorizer(stop_words='english')
            self.corpus = [f"{m['title']} {' '.join(m['genre'])} {m['overview']}".lower() for m in movies]
            self.tfidf_matrix = self.vectorizer.fit_transform(self.corpus)
            
        def recommend(self, query, top_k=6):
            query_vec = self.vectorizer.transform([query.lower()])
            similarities = cosine_similarity(query_vec, self.tfidf_matrix).flatten()
            top_indices = similarities.argsort()[-top_k:][::-1]
            return [self.movies[i] for i in top_indices if similarities[i] > 0.1] or self.movies[:top_k]
            
    return MovieRecommender(MOVIES)

# --- Streamlit UI Configuration ---
st.set_page_config(
    page_title="MovieFlow | Harshit Sharma",
    page_icon="🎬",
    layout="wide"
)

# Premium Aesthetic CSS
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;700;900&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
        background-color: #050505;
    }
    
    .stApp {
        background: radial-gradient(circle at 20% 20%, rgba(59, 130, 246, 0.05) 0%, transparent 40%),
                    radial-gradient(circle at 80% 80%, rgba(147, 51, 234, 0.05) 0%, transparent 40%);
    }
    
    .main-title {
        font-size: 4rem;
        font-weight: 900;
        text-align: center;
        margin-top: -2rem;
        background: linear-gradient(90deg, #fff, #3b82f6, #fff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -2px;
    }
    
    .subtitle {
        text-align: center;
        color: #6b7280;
        font-size: 1rem;
        letter-spacing: 5px;
        font-weight: 700;
        margin-bottom: 3rem;
        text-transform: uppercase;
    }
    
    .movie-card {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 24px;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        overflow: hidden;
        margin-bottom: 20px;
    }
    
    .movie-card:hover {
        transform: translateY(-8px) scale(1.02);
        background: rgba(255, 255, 255, 0.05);
        border-color: rgba(59, 130, 246, 0.4);
        box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
    }
    
    .card-img { width: 100%; height: 350px; object-fit: cover; }
    .card-content { padding: 1.5rem; }
    .rating { color: #f59e0b; font-weight: 900; font-size: 0.9rem; }
    .genre-tag { font-size: 0.7rem; color: #3b82f6; font-weight: 700; text-transform: uppercase; }
    
    .footer {
        text-align: center;
        padding-top: 5rem;
        padding-bottom: 2rem;
        color: #4b5563;
        font-size: 0.8rem;
    }
    
    .engineer-badge {
        background: rgba(59, 130, 246, 0.1);
        color: #3b82f6;
        padding: 2px 8px;
        border-radius: 6px;
        font-size: 10px;
        font-weight: 900;
        border: 1px solid rgba(59, 130, 246, 0.2);
    }
    </style>
""", unsafe_allow_html=True)

# Main Interface
st.markdown('<h1 class="main-title">MOVIEFLOW</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Next-Gen Cinema Discovery</p>', unsafe_allow_html=True)

recommender = get_recommender()

# Search Bar with centered layout
col_l, col_m, col_r = st.columns([1, 2, 1])
with col_m:
    search_query = st.text_input("", placeholder="Search movies, genres, or actors...", label_visibility="collapsed")

if search_query:
    st.markdown(f"### 🎯 Recommendations for '{search_query}'")
    results = recommender.recommend(search_query)
else:
    st.markdown("### 🔥 Trending Discoveries")
    results = MOVIES[:6]

# Optimized Grid Rendering
rows = [results[i:i + 3] for i in range(0, len(results), 3)]
for row in rows:
    cols = st.columns(3)
    for idx, movie in enumerate(row):
        with cols[idx]:
            st.markdown(f"""
                <div class="movie-card">
                    <img src="{movie['poster']}" class="card-img" />
                    <div class="card-content">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
                            <span class="rating">★ {movie['rating']}</span>
                            <span class="genre-tag">{movie['genre'][0]}</span>
                        </div>
                        <h3 style="margin: 0; font-size: 1.1rem; font-weight: 800; color: #fff;">{movie['title']}</h3>
                        <p style="font-size: 0.8rem; color: #9ca3af; line-height: 1.5; margin-top: 0.5rem;">{movie['overview'][:110]}...</p>
                    </div>
                </div>
            """, unsafe_allow_html=True)

# Footer Credit
st.markdown(f"""
    <div class="footer">
        <p>Engineered by <span style="color: #fff; font-weight: 700;">Harshit Sharma</span> <span class="engineer-badge">ML Engineer</span></p>
        <p>© 2026 MovieFlow AI | Built with Python & Scikit-Learn</p>
    </div>
""", unsafe_allow_html=True)
