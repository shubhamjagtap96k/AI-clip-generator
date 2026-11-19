# Shortify AI: Enterprise System Architecture & Engineering Blueprint

This document details the complete end-to-end architecture, mathematical models, multimodal AI algorithms, database schemas, and microservice infrastructure powering **Shortify AI** — an autonomous video repurposing platform built to rival and surpass OpusClip, Vidyo.ai, Vizard AI, and Klap App.

---

## 1. High-Level Microservice Architecture

```mermaid
flowchart TD
    subgraph ClientLayer["Frontend & Client Layer (Next.js 15)"]
        UI["Web App (React 19 / Tailwind / ShadCN)"]
        Player["Interactive 9:16 Video Player"]
        Studio["Studio Editor & Subtitle Customizer"]
        Opt["10x Content Optimizer & Hook Selector"]
    end

    subgraph GatewayLayer["API Gateway & Auth"]
        GW["FastAPI Gateway (Uvicorn ASGI)"]
        Auth["Clerk JWT Authentication & RBAC"]
        RateLimit["Redis Rate Limiter & Token Bucket"]
    end

    subgraph StorageLayer["Data & State Persistence"]
        PG[("PostgreSQL 16 (Relational State)")]
        RedisQueue[("Redis 7 (Celery Task Broker & Pub/Sub)")]
        S3Storage[("AWS S3 / MinIO (Media & Asset Store)")]
    end

    subgraph WorkerCluster["Distributed AI & Video Processing Cluster"]
        W_Ingest["Stream Downloader & Audio Extractor (yt-dlp)"]
        W_Whisper["Transcription Engine (Whisper Large-v3)"]
        W_Acoustic["Acoustic & Tone Analyzer (Librosa / F0)"]
        W_Visual["Visual & Face Centroid Tracker (OpenCV & MediaPipe)"]
        W_Viral["AI Multimodal Viral Scorer (>85 Threshold)"]
        W_Reframe["9:16 Smart Cropper (EMA Camera Pan & Zoom)"]
        W_Subtitles["Karaoke Subtitle Compiler (.ass Generator)"]
        W_Render["FFmpeg 60fps GPU Renderer (NVENC / loudnorm)"]
    end

    UI --> GW
    GW --> Auth
    GW --> RateLimit
    GW --> PG
    GW --> RedisQueue

    RedisQueue --> W_Ingest
    W_Ingest --> W_Whisper
    W_Whisper --> W_Acoustic
    W_Acoustic --> W_Visual
    W_Visual --> W_Viral
    W_Viral --> W_Reframe
    W_Reframe --> W_Subtitles
    W_Subtitles --> W_Render

    W_Render --> S3Storage
    W_Render --> PG
    RedisQueue -.->|Real-time SSE Status| GW
```

---

## 2. The 8-Stage Autonomous Processing Pipeline

```mermaid
sequenceDiagram
    autonumber
    actor User as Content Creator
    participant FE as Next.js 15 UI
    participant API as FastAPI Backend
    participant Q as Redis / Celery
    participant AI as AI & ML Engines
    participant GPU as FFmpeg GPU Worker
    participant S3 as S3 Storage

    User->>FE: Enter YouTube URL & Options
    FE->>API: POST /api/v1/videos/
    API->>Q: Enqueue process_video_pipeline
    API-->>FE: Return Job ID (Status: downloading)

    activate Q
    Q->>AI: 1. Download best 1080p MP4 + 16kHz mono WAV
    Q->>AI: 2. Transcribe via Whisper Large-v3 (Word-level timestamps)
    Q->>AI: 3. Compute Voice Excitement & Silence intervals
    Q->>AI: 4. Detect Faces & Scene cuts via OpenCV / MediaPipe
    Q->>AI: 5. Execute Viral Moment Scoring (>85/100 threshold)
    Q->>AI: 6. Calculate 16:9 -> 9:16 Crop Keyframes with EMA Pan
    Q->>AI: 7. Generate ASS Karaoke Subtitles (Hormozi, MrBeast, etc.)
    Q->>AI: 8. Synthesize 5 Hook Rewrites & 10 SEO Optimization packs
    deactivate Q

    User->>FE: Open Studio Editor (/editor/[clipId])
    FE->>API: GET /api/v1/clips/[clipId]
    API-->>FE: Return Clip Metadata, Timestamps & Subtitle JSON
    User->>FE: Review & Trigger 60 FPS Export
    FE->>API: POST /api/v1/exports/
    API->>GPU: Execute FFmpeg libass & loudnorm render
    GPU->>S3: Upload 1080x1920 MP4/MOV
    GPU-->>FE: Stream Progress & Provide Download URL
```

---

## 3. Viral Clip Detection Engine: Formula & Weights

To ensure exceptional audience retention and algorithmic velocity, every candidate video segment is evaluated across 10 distinct psychological and acoustic parameters.

### 3.1 Strict Scoring Formula

$$\text{Viral Score} = 0.30 R + 0.15 C + 0.15 E + 0.10 S + 0.10 V + 0.10 T + 0.10 D$$

Where:
- $R$: **Audience Retention Prediction** ($30\%$): Probability that a viewer stays through the entire short.
- $C$: **Curiosity Gap** ($15\%$): Contrast between known information and an unresolved question.
- $E$: **Emotional Intensity** ($15\%$): Combined acoustic excitement and narrative emotional stakes.
- $S$: **Surprise Factor** ($10\%$): Unexpected plot twist, counterintuitive fact, or cognitive friction.
- $V$: **Visual Activity** ($10\%$): Motion energy, face presence, and scene cut pacing.
- $T$: **Storytelling Score** ($10\%$): Coherence of Hook $\to$ Escalation $\to$ Climax $\to$ CTA.
- $D$: **Educational Value** ($10\%$): Actionable takeaway density per 10 seconds.

> **Threshold Guarantee**: Only segments with $\text{Viral Score} \ge 85.0$ are promoted to the user dashboard.

### 3.2 Narrative Timestamp Segmentation

Each selected short ($20-30$ seconds) is parsed into three precise functional timestamps:
1. **The Hook** ($0:00 - 0:04.5$): High-energy opening designed to capture the swipe feed.
2. **The Main Value** ($0:04.6 - \text{End} - 3.5\text{s}$): Compelling story or core insight delivery.
3. **The Call-to-Action (CTA)** (Final $3.0\text{s}$): Retention loop or subscription prompt.

---

## 4. Smart Reframing Engine (16:9 to 9:16)

When cropping landscape 16:9 ($1920 \times 1080$) to vertical 9:16 ($1080 \times 1920$), naive center-cropping loses off-center speakers. Shortify AI implements:

### 4.1 Exponential Moving Average (EMA) Camera Panning

To prevent jarring camera movements while tracking a moving speaker:

$$\hat{x}_t = \alpha \cdot x_{\text{target}, t} + (1 - \alpha) \cdot \hat{x}_{t-1}$$

- $\alpha = 0.15$ during normal speech (cinematic smooth glide).
- $\alpha = 1.0$ immediately upon scene cuts (instant camera switch).

### 4.2 Dynamic Punch-in Zooms

During emotional volume surges or pitch inflections (detected via Librosa RMS and $F_0$ variance), a $1.15\times - 1.25\times$ punch-in zoom is applied to heighten dramatic tension.

---

## 5. Subtitle Animation Architecture

The subtitle engine exports native **Advanced SubStation Alpha (.ass)** scripts compiled into FFmpeg via `libass`:

```
[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Style: Hormozi,Montserrat,68,&H0000FFFF,&H0000FF00,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,5,0,2,40,40,240,1

[Events]
Dialogue: 0,0:00:01.10,0:00:03.40,Hormozi,,0,0,0,,{\k35}NOBODY {\k40}TALKS {\c&H0000FF00\t(0,100,\fscx115\fscy115)}ABOUT THIS{\c&H0000FFFF}
```

### Supported Styles:
1. **Alex Hormozi**: Bold uppercase font, neon yellow base, lime green keywords, black outline.
2. **MrBeast**: Heavy stroke, yellow/red pop highlights, scale bounce, contextual emoji injections.
3. **Podcast**: Clean modern sans-serif, dark background badge, line-by-line highlight.
4. **Cinema**: Letter-spaced modern serif, subtle golden accent, elegant fade transitions.
5. **Motivational**: High-contrast kinetic typography with dynamic multi-color accents.

---

## 6. Database Entity Relationship (PostgreSQL)

```mermaid
erDiagram
    USERS ||--o{ VIDEOS : "owns"
    USERS ||--o| SUBSCRIPTIONS : "has"
    USERS ||--o{ TEAMS : "creates"
    TEAMS ||--o{ TEAM_MEMBERS : "contains"
    USERS ||--o{ TEAM_MEMBERS : "belongs_to"
    VIDEOS ||--o{ CLIPS : "generates"
    CLIPS ||--o{ EXPORT_JOBS : "renders"

    USERS {
        string id PK
        string clerk_id UK
        string email UK
        string full_name
        timestamp created_at
    }

    SUBSCRIPTIONS {
        string id PK
        string user_id FK
        string plan_tier
        int videos_processed_this_month
        int monthly_video_limit
        boolean is_active
    }

    VIDEOS {
        string id PK
        string user_id FK
        string source_url
        string title
        float duration_seconds
        string detected_language
        json transcript_json
        json audio_features_json
        string status
    }

    CLIPS {
        string id PK
        string video_id FK
        float start_time
        float end_time
        float duration
        float viral_score
        json score_breakdown
        string subtitle_style
        string subtitle_language
        json hook_variations
        json content_optimizations
        json b_roll_cues
        string status
    }

    EXPORT_JOBS {
        string id PK
        string clip_id FK
        string user_id FK
        int resolution_width
        int resolution_height
        int fps
        string file_format
        string status
        string output_s3_url
    }
```
