import gradio as gr
import json
import time
from graph import quiz_graph

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Cal+Sans&family=Poppins:wght@400;500;600&display=swap');

* { font-family: 'Poppins', sans-serif !important; }

/* ── FULL BACKGROUND ── */
body, .gradio-container, footer, gradio-app {
    background: #ddeeff !important;
}
.gradio-container {
    max-width: 1100px !important;
    margin: 0 auto !important;
}

/* ── HAPUS abu-abu default Gradio ── */
.gap, .form, .block, .box,
.gradio-group, .gr-group, .gr-box, .gr-form,
div[data-testid="column"], .gr-column,
.contain, .panel {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}

/* ── HEADER ── */
.app-header {
    text-align: center;
    padding: 2rem 1rem 0.5rem;
}
.tech-badge {
    display: inline-block;
    background: white;
    color: #5ab0e8;
    font-size: 0.7rem;
    font-weight: 500;
    padding: 5px 16px;
    border-radius: 20px;
    border: 1px solid #c2dcf5;
    margin-bottom: 0.9rem;
}
.app-title {
    font-family: 'Cal Sans' !important;
    font-size: 2.4rem !important;
    font-weight: 700 !important;
    color: #2a7abf !important;
    margin-bottom: 0.4rem !important;
    letter-spacing: -0.5px;
}
.app-subtitle {
    color: #7db3d8 !important;
    font-size: 0.88rem !important;
}
.deco-strip {
    text-align: center;
    font-size: 13px;
    color: #b5d4f4;
    letter-spacing: 6px;
    margin: 0.5rem 0 1rem;
}

/* ── KOLOM ── */
.left-col, .right-col {
    background: white !important;
    border: 1px solid #c2dcf5 !important;
    border-radius: 20px !important;
    padding: 1.4rem !important;
}

/* ── SECTION LABEL ── */
.section-label {
    font-size: 0.68rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.1em !important;
    color: #5ab0e8 !important;
    text-transform: uppercase !important;
    margin-bottom: 1rem !important;
    padding: 5px 12px !important;
    background: #eef7fd !important;
    border-radius: 8px !important;
    border: 1px solid #c2dcf5 !important;
    display: inline-block !important;
}

/* ── INPUT ── */
input[type="text"], textarea, input[type="number"] {
    background: #f0f8ff !important;
    border: 1px solid #c2dcf5 !important;
    border-radius: 12px !important;
    color: #2a7abf !important;
    font-family: 'Poppins', sans-serif !important;
    font-size: 0.88rem !important;
}
input[type="text"]:focus, textarea:focus {
    border-color: #5ab0e8 !important;
    box-shadow: 0 0 0 3px #ddeeff !important;
}
input[type="text"]::placeholder, textarea::placeholder {
    color: #b0d2ea !important;
}
label span, .label-wrap span {
    color: #5a8db5 !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
}

/* ── SLIDER ── */
input[type="range"] {
    -webkit-appearance: none !important;
    appearance: none !important;
    height: 5px !important;
    border-radius: 10px !important;
    background: #c2dcf5 !important;
    outline: none !important;
    border: none !important;
    width: 100% !important;
}
input[type="range"]::-webkit-slider-thumb {
    -webkit-appearance: none !important;
    appearance: none !important;
    width: 18px !important;
    height: 18px !important;
    border-radius: 50% !important;
    background: #5ab0e8 !important;
    cursor: pointer !important;
    border: 3px solid white !important;
    box-shadow: 0 2px 6px #5ab0e850 !important;
}
input[type="range"]::-webkit-slider-runnable-track {
    background: #c2dcf5 !important;
    border-radius: 10px !important;
    height: 5px !important;
}
input[type="range"]::-moz-range-thumb {
    width: 18px !important;
    height: 18px !important;
    border-radius: 50% !important;
    background: #5ab0e8 !important;
    cursor: pointer !important;
    border: 3px solid white !important;
}
input[type="range"]::-moz-range-track {
    background: #c2dcf5 !important;
    border-radius: 10px !important;
    height: 5px !important;
}

/* ── RADIO ── */
fieldset { border: none !important; background: transparent !important; }
input[type="radio"] { accent-color: #5ab0e8 !important; }
.wrap { gap: 8px !important; }
.wrap label {
    background: #f0f8ff !important;
    border: 1px solid #c2dcf5 !important;
    border-radius: 10px !important;
    padding: 7px 18px !important;
    color: #5a8db5 !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    cursor: pointer !important;
    transition: all 0.15s !important;
}
.wrap label:has(input:checked) {
    background: #5ab0e8 !important;
    border-color: #5ab0e8 !important;
    color: white !important;
    font-weight: 600 !important;
}

/* ── BUTTON ── */
button.primary, .gr-button-primary, button[variant="primary"] {
    background: #7ec8f0 !important;
    border: none !important;
    border-radius: 14px !important;
    font-family: 'Poppins', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    color: white !important;
    padding: 13px !important;
    box-shadow: 0 4px 16px #7ec8f060 !important;
    transition: all 0.2s !important;
}
button.primary:hover {
    background: #5ab0e8 !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 20px #5ab0e870 !important;
}

/* ── HOW IT WORKS ── */
.how-it-works {
    margin-top: 1.2rem;
    background: #f0f8ff;
    border: 1px solid #c2dcf5;
    border-radius: 14px;
    padding: 1rem 1.1rem;
}
.how-title {
    font-size: 0.68rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    color: #5ab0e8;
    text-transform: uppercase;
    margin-bottom: 0.7rem;
}
.how-item {
    font-size: 0.78rem;
    color: #5a8db5;
    padding: 5px 0;
    line-height: 1.5;
    border-bottom: 1px dashed #ddeeff;
}
.how-item:last-child { border-bottom: none; }

/* ── OUTPUT MARKDOWN ── */
.output-markdown {
    background: #f8fcff !important;
    border: 1px solid #c2dcf5 !important;
    border-radius: 16px !important;
    padding: 1.25rem !important;
    min-height: 100px !important;
}

/* ── ACCORDION ── */
details {
    border: 1px solid #c2dcf5 !important;
    border-radius: 14px !important;
    background: #f8fcff !important;
    overflow: hidden !important;
    margin-top: 0.75rem !important;
}
details summary {
    color: #5ab0e8 !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    padding: 10px 14px !important;
}

/* ── FOOTER ── */
.footer-pills {
    display: flex;
    gap: 8px;
    justify-content: center;
    flex-wrap: wrap;
    padding: 0.5rem 0 2rem;
}
.footer-pill {
    font-size: 0.7rem;
    font-weight: 500;
    padding: 5px 14px;
    border-radius: 20px;
    background: white;
    color: #5ab0e8;
    border: 1px solid #c2dcf5;
}
"""

# ── Format hasil quiz ──────────────────────────────
def format_quiz_markdown(quiz: dict) -> str:
    md = f"## 📋 {quiz['topic']}\n\n"
    md += f"> **Kesulitan:** {quiz['difficulty']} &nbsp;|&nbsp; "
    md += f"**Jumlah Soal:** {len(quiz['questions'])}\n\n"
    md += "---\n\n"
    for q in quiz["questions"]:
        md += f"### 🔵 Soal {q['id']}\n\n"
        md += f"**{q['question']}**\n\n"
        for k, v in q["options"].items():
            if k == q["correct_answer"]:
                md += f"✅ **{k}.** {v}\n\n"
            else:
                md += f"🔹 **{k}.** {v}\n\n"
        md += f"💡 *{q['explanation']}*\n\n"
        md += "---\n\n"
    return md

# ── Format validasi ────────────────────────────────
def format_validation(validation: dict, is_valid: bool) -> str:
    if is_valid:
        return "✅ **Semua soal valid!** Telah divalidasi oleh LangGraph · Traced by LangSmith 🔍"
    issues = validation.get("issues", [])
    md = "⚠️ **Ada catatan dari validator:**\n\n"
    for issue in issues:
        md += f"- {issue}\n"
    return md

# ── Fungsi utama ───────────────────────────────────
def generate_quiz_ui(topic, num_questions, difficulty):
    if not topic.strip():
        return (
            "❌ **Topik tidak boleh kosong!** Silakan masukkan topik quiz.",
            "", ""
        )

    start = time.time()
    initial_state = {
        "topic": topic.strip(),
        "num_questions": int(num_questions),
        "difficulty": difficulty,
        "quiz_data": None,
        "validation_result": None,
        "is_valid": False,
        "error": None,
        "retry_count": 0
    }

    result = quiz_graph.invoke(initial_state)
    elapsed = round(time.time() - start, 1)

    if result.get("error"):
        return (f"❌ **Terjadi error:** {result['error']}", "", "")

    quiz = result["quiz_data"]
    validation = result.get("validation_result", {})
    is_valid = result.get("is_valid", False)

    quiz_md = format_quiz_markdown(quiz)
    valid_md = format_validation(validation, is_valid)
    valid_md += f"\n\n⏱️ *Waktu generate: {elapsed} detik*"
    raw_json = json.dumps(quiz, ensure_ascii=False, indent=2)

    return quiz_md, valid_md, raw_json

# ── Bangun UI ──────────────────────────────────────
with gr.Blocks(css=CSS, title="Quiz Generator🐳") as demo:

    gr.HTML("""
    <div class="app-header">
        <div class="tech-badge">✨ Powered by LangChain · LangGraph · LangSmith · Gemini</div>
        <div class="app-title">Quiz Generator🐳</div>
        <div class="app-subtitle">Generate soal quiz otomatis dari topik apapun yang kamu mau!</div>
    </div>
    <div class="deco-strip">· · · ✦ · · · ✦ · · · ✦ · · · ✦ · · ·</div>
    """)

    with gr.Row(equal_height=False):

        # ── KOLOM KIRI ─────────────────────────────
        with gr.Column(scale=1, elem_classes="left-col"):
            gr.HTML('<div class="section-label">⚙️ Pengaturan Quiz</div>')

            topic_input = gr.Textbox(
                label="Topik Quiz",
                placeholder="contoh: Fotosintesis, Python OOP, Sejarah Indonesia...",
                lines=3
            )
            num_questions_input = gr.Slider(
                label="Jumlah Soal",
                minimum=3,
                maximum=10,
                value=5,
                step=1
            )
            difficulty_input = gr.Radio(
                label="Tingkat Kesulitan",
                choices=["Mudah", "Sedang", "Sulit"],
                value="Sedang"
            )
            generate_btn = gr.Button(
                "🚀 Generate Quiz!",
                variant="primary",
                size="lg"
            )
            gr.HTML("""
            <div class="how-it-works">
                <div class="how-title">✦ Cara Kerja Sistem</div>
                <div class="how-item">🔗 <b>LangChain</b> — prompt & koneksi ke Gemini</div>
                <div class="how-item">🌿 <b>LangGraph</b> — alur generate → validasi → output</div>
                <div class="how-item">📊 <b>LangSmith</b> — tracing & monitoring semua proses</div>
            </div>
            """)

        # ── KOLOM KANAN ────────────────────────────
        with gr.Column(scale=2, elem_classes="right-col"):
            gr.HTML('<div class="section-label">📋 Hasil Quiz</div>')
            quiz_output = gr.Markdown(
                value="*Hasil quiz akan muncul di sini setelah kamu klik Generate!* 🩵",
                elem_classes="output-markdown"
            )

            gr.HTML('<div class="section-label" style="margin-top:1.25rem">🛡️ Status Validasi</div>')
            validation_output = gr.Markdown(
                value="*Status validasi LangGraph akan muncul di sini...*",
                elem_classes="output-markdown"
            )

            with gr.Accordion("🔍 Raw JSON Output", open=False):
                json_output = gr.Code(language="json", label="JSON Data")

    gr.HTML("""
    <div class="deco-strip" style="margin-top:1rem">· · · ✦ · · · ✦ · · · ✦ · · · ✦ · · ·</div>
    <div class="footer-pills">
        <span class="footer-pill">🔗 LangChain</span>
        <span class="footer-pill">🌿 LangGraph</span>
        <span class="footer-pill">📊 LangSmith</span>
        <span class="footer-pill">🤖 Gemini 2.5 Flash</span>
        <span class="footer-pill">🎨 Gradio</span>
    </div>
    """)

    generate_btn.click(
        fn=generate_quiz_ui,
        inputs=[topic_input, num_questions_input, difficulty_input],
        outputs=[quiz_output, validation_output, json_output]
    )

if __name__ == "__main__":
    demo.launch()