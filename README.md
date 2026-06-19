# 🎯 Quiz Generator — AI-Powered Quiz System

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-0.3+-1C3C3C?style=flat-square&logo=langchain&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-0.2+-blue?style=flat-square)
![LangSmith](https://img.shields.io/badge/LangSmith-Enabled-green?style=flat-square)
![Gemini](https://img.shields.io/badge/Gemini-2.5_Flash-4285F4?style=flat-square&logo=google&logoColor=white)
![Gradio](https://img.shields.io/badge/Gradio-UI-orange?style=flat-square)

Sistem **Quiz Generator otomatis** berbasis NLP/LLM yang dapat membuat soal pilihan ganda dari topik apapun. Dibangun menggunakan **LangChain**, **LangGraph**, dan **LangSmith** dengan Google Gemini sebagai LLM provider.

## Fitur Utama

- **Generate soal otomatis** dari topik apapun menggunakan Google Gemini
- **Validasi soal** — setiap soal yang dibuat divalidasi kualitasnya secara otomatis
- **Retry otomatis** — jika soal tidak valid, sistem akan generate ulang (maks 2x)
- **Monitoring real-time** via LangSmith dashboard
- **Pilihan tingkat kesulitan** — Mudah, Sedang, Sulit
- **Jumlah soal fleksibel** — 3 sampai 10 soal
- **Raw JSON output** — bisa digunakan untuk integrasi sistem lain

## Tech Stack

| Library | Fungsi | Versi |
|---|---|---|
| **LangChain** | Prompt template, LLM chain, output parser | `^0.3` |
| **LangGraph** | Workflow graph: generate → validasi → output | `^0.2` |
| **LangSmith** | Tracing, monitoring, logging semua LLM call | `^0.1` |
| **langchain-google-genai** | Koneksi ke Google Gemini API | `^2.0` |
| **Gradio** | Web UI interface | `^4.0` |
| **Python-dotenv** | Manajemen environment variable | `^1.0` |


## Struktur Project

quiz-generator/
├── .env                # API keys (tidak di-push ke GitHub)
├── .gitignore
├── app.py              # UI Gradio + fungsi utama
├── graph.py            # LangGraph workflow
├── chains.py           # LangChain prompt & chain
├── main.py             # Testing via terminal
├── requirements.txt
└── README.md

## Cara Instalasi
### 1. Clone repository

```bash
git clone https://github.com/username/quiz-generator.git
cd quiz-generator
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Setup API Keys
Buat file `.env` di root folder:

```env
GOOGLE_API_KEY=isi_api_key_gemini_kamu
LANGCHAIN_API_KEY=isi_api_key_langsmith_kamu
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=quiz-generator
```

- Dapatkan Gemini API Key di: https://aistudio.google.com
- Dapatkan LangSmith API Key di: https://smith.langchain.com

### 4. Jalankan aplikasi
```bash
python app.py
```

Buka browser ke **http://localhost:7860**

## Alur Kerja Sistem (LangGraph)

Input Topik
│
▼
┌─────────────┐
│   Generate  │  ← LangChain: quiz_chain (Gemini + PromptTemplate)
│    Quiz     │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   Validasi  │  ← LangChain: validation_chain
│    Soal     │
└──────┬──────┘
       │
   ┌───┴───┐
   │ Valid?│
   └───┬───┘ 
   Ya  |   Tidak (retry maks 2x)
    │          │
    │          └──► Generate ulang
    ▼
┌─────────────┐
│   Format    │
│   Output    │
└──────┬──────┘
       │
       ▼
Hasil Quiz

## 📦 Requirements

Buat file `requirements.txt`:
langchain>=0.3.0
langchain-google-genai>=2.0.0
langchain-core>=0.3.0
langgraph>=0.2.0
langsmith>=0.1.0
gradio>=4.0.0
python-dotenv>=1.0.0

## Monitoring dengan LangSmith

Setiap kali quiz di-generate, semua proses otomatis tercatat di LangSmith:
1. Buka **https://smith.langchain.com**
2. Pilih project **quiz-generator**
3. Lihat trace lengkap setiap run — input, output, latency, token usage

## 👩‍💻 Developer

**Haniyah Fitri Ansory**
NPM: 233510253
Kelas: A

## 🖼️ Screenshot

### Tampilan Utama
![App Screenshot](screenshots/main.png)
### Hasil Quiz
![Quiz Result](screenshots/result.png)
### LangSmith Tracing
![LangSmith](screenshots/langsmith.png)
