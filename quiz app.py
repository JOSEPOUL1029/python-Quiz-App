questions = [
    ("What is the capital of Tanzania?", ["Nairobi", "Dodoma", "Dar es Salaam", "Kampala"], "Dodoma"),
    ("What is 5 x 6?", ["25", "30", "35", "40"], "30"),
    ("Which planet is called the Red Planet?", ["Venus", "Jupiter", "Mars", "Saturn"], "Mars"),
    ("What is the boiling point of water (°C)?", ["90", "95", "100", "110"], "100"),
    ("Who invented the telephone?", ["Edison", "Newton", "Bell", "Tesla"], "Bell"),
]


def show_options(options):
    for i, option in enumerate(options, 1):
        print(f"  {i}. {option}")


def get_answer():
    while True:
        answer = input("Your answer (1-4): ").strip()
        if answer in ["1", "2", "3", "4"]:
            return int(answer)
        print("  ⚠️  Please enter a number between 1 and 4.")


def show_result(score, total):
    print("\n" + "=" * 40)
    print(f"  Final Score: {score} / {total}")

    if score == total:
        print("  🏆 Perfect! Excellent work!")
    elif score >= 3:
        print("  👍 Good job! Keep it up!")
    else:
        print("  📚 Keep practicing!")

    print("=" * 40 + "\n")


def run_quiz():
    print("\n" + "=" * 40)
    print("    Welcome to the Quiz App 🎯")
    print("=" * 40)

    score = 0

    for number, (question, options, correct) in enumerate(questions, 1):
        print(f"\nQ{number}: {question}")
        show_options(options)

        choice = get_answer()
        selected = options[choice - 1]

        if selected == correct:
            print("  ✅ Correct!")
            score += 1
        else:
            print(f"  ❌ Wrong! Correct answer: {correct}")

    show_result(score, len(questions))


run_quiz()
