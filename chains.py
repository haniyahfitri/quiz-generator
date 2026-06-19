from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import JsonOutputParser
from langsmith import traceable
import os
from dotenv import load_dotenv

# Membaca file .env
load_dotenv()

# Ambil API Key dari environment variable
api_key = os.getenv("GOOGLE_API_KEY")

# Sistem Pengaman: Cek apakah API Key kosong atau tidak
if not api_key:
    raise ValueError(
        "❌ ERROR: API Key tidak ditemukan!\n"
        "Pastikan:\n"
        "1. Kamu sudah membuat file bernama '.env' (pakai titik di depan, tanpa .txt)\n"
        "2. Isinya adalah: GOOGLE_API_KEY=isi_api_key_kamu_di_sini\n"
        "3. File .env diletakkan di folder yang sama dengan main.py"
    )

# Inisialisasi Gemini menggunakan API Key yang sudah divalidasi
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=api_key,
    temperature=0.7,
    api_version="v1"
)

# Prompt untuk generate soal quiz
quiz_prompt = PromptTemplate(
    input_variables=["topic", "num_questions", "difficulty"],
    template="""
Kamu adalah pembuat soal quiz profesional. 
Buat {num_questions} soal pilihan ganda tentang topik: {topic}
Tingkat kesulitan: {difficulty}

Format output HARUS berupa JSON seperti berikut, tanpa teks lain apapun:
{{
  "topic": "{topic}",
  "difficulty": "{difficulty}",
  "questions": [
    {{
      "id": 1,
      "question": "teks pertanyaan",
      "options": {{
        "A": "pilihan A",
        "B": "pilihan B",
        "C": "pilihan C",
        "D": "pilihan D"
      }},
      "correct_answer": "A",
      "explanation": "penjelasan mengapa jawaban ini benar"
    }}
  ]
}}
"""
)

# Prompt untuk validasi soal
validation_prompt = PromptTemplate(
    input_variables=["questions_json"],
    template="""
Periksa soal quiz berikut. Pastikan:
1. Setiap soal punya tepat 4 pilihan (A, B, C, D)
2. Jawaban benar valid (hanya A/B/C/D)
3. Penjelasan masuk akal

Data soal:
{questions_json}

Jawab HANYA dengan JSON berikut, tanpa teks lain:
{{
  "is_valid": true,
  "issues": []
}}
"""
)

# Chain: generate soal
quiz_chain = quiz_prompt | llm | JsonOutputParser()

# Chain: validasi soal
validation_chain = validation_prompt | llm | JsonOutputParser()

# ── Fungsi dengan @traceable untuk LangSmith ──────

@traceable(name="🎯 Generate Quiz Chain")
def run_quiz_chain(topic: str, num_questions: int, difficulty: str) -> dict:
    """
    Menjalankan chain generate soal quiz.
    Di-trace oleh LangSmith untuk monitoring.
    """
    return quiz_chain.invoke({
        "topic": topic,
        "num_questions": num_questions,
        "difficulty": difficulty
    })

@traceable(name="✅ Validation Chain")
def run_validation_chain(questions_json: str) -> dict:
    """
    Menjalankan chain validasi soal quiz.
    Di-trace oleh LangSmith untuk monitoring.
    """
    return validation_chain.invoke({
        "questions_json": questions_json
    })