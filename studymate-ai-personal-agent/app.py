from agent import StudyMateAgent


def print_header():
    print("\n" + "=" * 60)
    print("🎓 StudyMate AI - Personal Study Coach")
    print("=" * 60)
    print("Ask questions about your study notes.")
    print("Type 'quiz' to generate a quiz.")
    print("Type 'plan' to create a study plan.")
    print("Type 'exit' to quit.")
    print("=" * 60)


def main():
    print_header()

    try:
        agent = StudyMateAgent()
    except ValueError as error:
        print(f"\n❌ Configuration error: {error}")
        return

    while True:
        question = input("\n📚 You: ").strip()

        if not question:
            print("Please enter a question.")
            continue

        if question.lower() in {"exit", "quit"}:
            print("\n👋 Goodbye! Keep learning.")
            break

        if question.lower() == "quiz":
            question = (
                "Create 5 multiple-choice questions from my study notes. "
                "Include four options for each question and clearly show "
                "the correct answer with a short explanation."
            )

        elif question.lower() == "plan":
            question = (
                "Create a realistic study revision plan using the topics "
                "available in my study notes. Include study sessions, "
                "short breaks, and revision time."
            )

        print("\n🤖 StudyMate AI: Thinking...\n")

        try:
            answer = agent.ask(question)
            print(answer)

        except Exception as error:
            print(f"\n❌ Something went wrong: {error}")


if __name__ == "__main__":
    main()