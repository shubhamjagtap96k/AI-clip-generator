# Shortify AI ⚡

> **Autonomous Long-to-Shorts Video Repurposing Platform with Multimodal AI Viral Detection, Smart 9:16 Reframing, and Kinetic Animated Subtitles.**

Shortify AI automatically transforms long YouTube videos, podcasts, interviews, and webinars into high-retention, ready-to-upload YouTube Shorts, TikToks, and Instagram Reels. Engineered to surpass OpusClip, Vidyo.ai, Vizard AI, and Klap App with enterprise-grade architecture, precision acoustics, and deep narrative psychology.

---

## 🌟 Core Features & Capabilities

- **YouTube Ingestion & Audio Demuxing**: High-speed stream extraction via `yt-dlp` producing clean 1080p MP4 and 16kHz mono WAV streams.
- **Whisper Large-v3 Transcription**: Word-level timestamp precision with native multi-language detection across 8 languages (English, Hindi, Marathi, Spanish, French, German, Arabic, Japanese).
- **Multimodal AI Viral Detection Engine**:
  - Implements the strict weighted scoring formula:
    $$\text{Final Score} = 30\% \text{ Retention} + 15\% \text{ Curiosity} + 15\% \text{ Emotion} + 10\% \text{ Surprise} + 10\% \text{ Visual} + 10\% \text{ Storytelling} + 10\% \text{ Educational}$$
  - **Threshold Filter**: Isolates only clips scoring strictly above **85/100**.
  - **Narrative Segmentation**: Automatically isolates Hook, Main Value, and Call-to-Action (CTA) timestamps.
- **OpenCV & MediaPipe Smart 9:16 Reframing**:
  - Converts horizontal 16:9 videos to vertical 9:16.
  - Active speaker face centering with Exponential Moving Average (EMA) camera pan smoothing to eliminate jitter.
  - Dynamic punch-in zooms ($1.15\times - 1.25\times$) during emotional peaks and volume surges.
- **Kinetic Subtitle Engine (5 Viral Styles)**:
  - **Alex Hormozi Style**: Bold uppercase, neon yellow base with lime green keyword accents.
  - **MrBeast Style**: Heavy black stroke, yellow/red pop highlights, word-by-word bounce animations, and contextual emoji injections (💰, 🔥, 💀, 🤫).
  - **Podcast Style**: Clean modern typography with subtle background badges.
  - **Cinema Style**: Elegant modern serif with golden accents.
  - **Motivational Style**: Kinetic gradient typography with high contrast.
- **Hook Improvement AI**:
  - Analyzes the opening 3 seconds of each clip and generates **5 high-retention alternative hooks** using curiosity gaps, pattern interrupts, and loss aversion.
- **AI Content Optimization**:
  - Generates **10 complete distribution packages** per clip: YouTube Shorts Titles, SEO Descriptions, Trending Hashtags, Keywords, and High-Contrast Thumbnail Text.
- **Automated Contextual B-Roll**:
  - Detects static talking-head moments ($> 3.0$ seconds without visual movement) and automatically overlays relevant B-roll footage, 3D graphics, and motion backgrounds.
- **Master 60 FPS Export Pipeline**:
  - Production-grade FFmpeg rendering with GPU acceleration (`h264_nvenc` fallback to `libx264`), ASS subtitle burning, and EBU R128 loudness normalization (-14 LUFS).

---

## 🏗️ Architecture & Tech Stack

```
AI-clip-generator/
├── backend/                  # FastAPI 0.115 + Celery + Async SQLAlchemy
│   ├── app/
│   │   ├── api/v1/          # RESTful Endpoints (Videos, Clips, Subtitles, Hooks, Exports, Billing)
│   │   ├── core/            # Config, DB connection pooling, Redis client, Clerk JWT auth
│   │   ├── models/          # PostgreSQL SQLAlchemy ORM models (Users, Teams, Videos, Clips, Exports)
│   │   ├── schemas/         # Pydantic v2 Request/Response validation schemas
│   │   ├── services/        # AI & Video Processing Engines:
│   │   │   ├── downloader.py          # yt-dlp video & audio ingestion
│   │   │   ├── transcriber.py         # Whisper Large-v3 word timestamps
│   │   │   ├── voice_analyzer.py      # Librosa pitch (F0), RMS & silence detection
│   │   │   ├── visual_analyzer.py     # OpenCV face tracking & scene cut detection
│   │   │   ├── viral_scorer.py        # Multimodal AI viral scoring (>85 filter)
│   │   │   ├── smart_cropper.py       # 16:9 to 9:16 EMA reframing & punch-in zoom
│   │   │   ├── subtitle_engine.py     # ASS karaoke animation & 5 style presets
│   │   │   ├── hook_engine.py         # 5 viral hook rewrites
│   │   │   ├── content_optimizer.py   # 10x SEO & social metadata generator
│   │   │   ├── broll_engine.py        # Automated static speech B-roll overlays
│   │   │   └── export_renderer.py     # FFmpeg 60fps MP4/MOV rendering
│   │   └── workers/         # Celery async background processing tasks
│   ├── alembic/             # Database migration scripts
│   ├── requirements.txt     # Python production dependencies
│   └── Dockerfile           # Backend & Worker container definition with FFmpeg & libass
│
├── frontend/                 # Next.js 15 (App Router) + React 19 + TailwindCSS + ShadCN
│   ├── src/
│   │   ├── app/
│   │   │   ├── page.tsx               # High-converting SaaS landing page
│   │   │   ├── dashboard/page.tsx     # URL ingestion, batch mode & shorts library
│   │   │   ├── editor/[clipId]/page.tsx # Studio editor with 9:16 player & tools
│   │   │   └── pricing/page.tsx       # Subscription tiers & Stripe integration
│   │   ├── components/
│   │   │   ├── editor/                # VideoPlayer916, SubtitleStyler, HookSelector, etc.
│   │   │   └── dashboard/             # ClipCard, Queue trackers
│   │   ├── lib/                       # API clients & style preset definitions
│   │   └── types/                     # Full TypeScript interfaces
│   ├── package.json
│   └── Dockerfile
│
├── docker-compose.yml        # Multi-container orchestration (PostgreSQL, Redis, MinIO, API, Worker, Next.js)
├── ARCHITECTURE.md           # In-depth architectural blueprint & ER diagrams
└── .github/workflows/ci.yml  # GitHub Actions CI/CD pipeline
```

---

## 🚀 Quickstart Guide

### 1. Run with Docker Compose (Recommended)

To start the full stack including PostgreSQL, Redis, MinIO S3, FastAPI backend, Celery workers, and Next.js frontend:

```bash
# 1. Clone repository & configure environment
cp .env.example .env

# 2. Build and launch all services
docker compose up --build -d

# 3. View running containers
docker compose ps
```

- **Frontend Application**: [http://localhost:3000](http://localhost:3000)
- **FastAPI Interactive Swagger Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **MinIO S3 Console**: [http://localhost:9001](http://localhost:9001)

---

### 2. Manual Development Setup

#### Backend Setup

```bash
cd backend
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt

# Run migrations
alembic upgrade head

# Start API server
uvicorn backend.app.main:app --reload --port 8000

# Start Celery Worker (in separate terminal)
celery -A backend.app.workers.celery_app.celery_app worker --loglevel=info
```

#### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Visit [http://localhost:3000](http://localhost:3000) in your browser.

---

## 💎 Monetization & Subscription Plans

| Feature | Free ($0/mo) | Starter ($19/mo) | Creator ($49/mo) | Agency ($99/mo) |
|---|---|---|---|---|
| **Monthly Video Quota** | 3 videos | 30 videos | 100 videos | **Unlimited** |
| **Shorts Per Video** | Up to 5 shorts | Up to 10 shorts | **Unlimited** | **Unlimited** |
| **Rendering Quality** | 720p/1080p (30fps) | 1080x1920 (60fps) | 1080x1920 (60fps) | 1080x1920 (60fps) |
| **Subtitle Styles** | Hormozi & MrBeast | All 5 Presets | All 5 Presets + Custom | Custom Brand Fonts |
| **Hook Improvement AI** | ❌ | 5 Rewrites | 5 Rewrites + Retention | Unlimited Rewrites |
| **Automated B-Roll** | ❌ | Basic Overlays | Dynamic 3D Graphics | Custom Stock Assets |
| **Multi-Language Subtitles** | English only | English only | 8 Native Languages | 8 Native Languages |
| **Team Workspace** | 1 user | 1 user | 3 seats | Up to 10 seats |
| **Batch Processing** | ❌ | ❌ | ❌ | 10 URLs simultaneously |
| **Watermark** | Yes | No | No | No |

---

## 🧪 Testing

Execute the test suite verifying the viral scoring formula, subtitle generation, smart reframing keyframes, and hook rewrites:

```bash
python -c "import sys; sys.path.insert(0, '.'); from backend.tests.test_viral_engine import test_viral_scoring_formula, test_subtitle_engine_generation, test_hook_alternatives_generation, test_smart_cropper_keyframes; test_viral_scoring_formula(); test_subtitle_engine_generation(); test_hook_alternatives_generation(); test_smart_cropper_keyframes(); print('ALL TESTS PASSED!')"
```

---

## 📄 License

MIT License. Built for creators and developers by the Shortify AI team.
