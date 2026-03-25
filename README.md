# 🎬 Movie Discovery Web App (MovieFlow)

A modern, production-ready web application for discovering trending, now-playing, and upcoming movies in real-time. Built with **React**, **FastAPI**, and **TMDB API**.

## 🚀 Features

- **Real-Time Data**: Fetches latest data from TMDB (The Movie Database).
- **Glassmorphism UI**: High-end aesthetic with dark mode and smooth animations.
- **Movie Details**: Full info with cast, budget, revenue, and YouTube trailers.
- **Smart Recommendations**: Suggests similar movies using TMDB's algorithm.
- **Global Reach**: Includes Hollywood, Bollywood, and more.
- **Responsive Design**: Mobile-first approach for all screen sizes.

---

## 🛠️ Tech Stack

- **Frontend**: React, Vite, Tailwind CSS, Framer Motion, Lucide icons.
- **Backend**: FastAPI, Python, httpx, python-dotenv.
- **API**: TMDB API integration.

---

## 🔑 Setup & Installation (MANDATORY)

### 1. Get a TMDB API Key
1. Sign up on [The Movie Database (TMDB)](https://www.themoviedb.org/).
2. Go to **Settings > API** to generate your API key.

### 2. Configure Environment Variables
Create a `.env` file in the `backend/` directory:

```env
TMDB_API_KEY=your_key_here
BASE_URL=https://api.themoviedb.org/3
IMAGE_BASE_URL=https://image.tmdb.org/t/p/w500
TRAILER_BASE_URL=https://www.youtube.com/embed/
```

### 3. Install Dependencies
**Backend:**
```bash
cd backend
pip install -r requirements.txt
```

**Frontend:**
```bash
cd frontend
npm install
```

### 4. Run the Servers
Execute the `start_servers.bat` script or:
- Backend: `uvicorn app.main:app --reload` (from `backend` folder)
- Frontend: `npm run dev` (from `frontend` folder)

---

## 🎯 Smart Features
- **Dynamic Backdrop**: Responsive hero section changes based on trending data.
- **Smart Search**: Filter by industry (Bollywood, Hollywood).
- **Auto-Refresh**: Polls for new data periodically.

---

*Made with ❤️ by Harshit Sharma ML Engineer*
