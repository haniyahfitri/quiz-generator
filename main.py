from graph import quiz_graph

def run_quiz_generator(topic, num_questions=5, difficulty="Sedang"):
    initial_state = {
        "topic": topic,
        "num_questions": num_questions,
        "difficulty": difficulty,
        "quiz_data": None,
        "validation_result": None,
        "is_valid": False,
        "error": None,
        "retry_count": 0
    }

    result = quiz_graph.invoke(initial_state)

    if result.get("error"):
        print(f"Error: {result['error']}")
        return None

    quiz = result["quiz_data"]
    print(f"\n✅ Quiz berhasil dibuat!")
    print(f"Topik: {quiz['topic']}")
    print(f"Jumlah soal: {len(quiz['questions'])}")
    print(f"Valid: {result['is_valid']}\n")

    for q in quiz["questions"]:
        print(f"Soal {q['id']}: {q['question']}")
        for k, v in q["options"].items():
            print(f"  {k}. {v}")
        print(f"  Jawaban: {q['correct_answer']}")
        print(f"  Penjelasan: {q['explanation']}\n")

    return result

if __name__ == "__main__":
    run_quiz_generator("Fotosintesis", num_questions=3, difficulty="Mudah")