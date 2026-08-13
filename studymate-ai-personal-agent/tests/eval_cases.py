from agent import StudyMateAgent


def run_eval(agent, test_number, title, question, expected):
    print("\n" + "=" * 70)
    print(f"TEST {test_number}: {title}")
    print("=" * 70)

    print(f"\nQuestion:\n{question}")

    try:
        answer = agent.ask(question)

        print("\nAgent Response:")
        print("-" * 70)
        print(answer)

        print("\nExpected Behavior:")
        print(expected)

        print("\nStatus: REVIEW REQUIRED")

    except Exception as error:
        print(f"\n❌ Test failed: {error}")


def main():
    print("\n🧪 StudyMate AI - Evaluation Suite")
    print("=" * 70)

    try:
        agent = StudyMateAgent()
    except ValueError as error:
        print(f"\n❌ Configuration error: {error}")
        return

    evaluations = [
        {
            "title": "Concept Explanation",
            "question": "Explain process states in simple words.",
            "expected": (
                "The agent should explain New, Ready, Running, "
                "Waiting, and Terminated states clearly."
            ),
        },
        {
            "title": "Notes-Based Question",
            "question": (
                "According to my notes, what are the advantages "
                "of database normalization?"
            ),
            "expected": (
                "The answer should mention reducing redundancy, "
                "improving consistency, reducing update anomalies, "
                "and improving database organization."
            ),
        },
        {
            "title": "Quiz Generation",
            "question": (
                "Create 5 multiple-choice questions about "
                "CPU scheduling from my notes."
            ),
            "expected": (
                "The agent should generate 5 relevant MCQs with "
                "four options and clearly identify the correct answers."
            ),
        },
        {
            "title": "Study Plan",
            "question": (
                "Create a realistic revision plan using the topics "
                "in my notes. I have 3 hours available."
            ),
            "expected": (
                "The agent should create a practical schedule with "
                "reasonable study sessions, revision time, and breaks."
            ),
        },
        {
            "title": "Missing Information",
            "question": (
                "According to my notes, explain deadlock prevention "
                "in operating systems."
            ),
            "expected": (
                "The agent should clearly state that deadlock "
                "prevention information is not present in the "
                "provided notes rather than pretending it is."
            ),
        },
    ]

    for number, evaluation in enumerate(evaluations, start=1):
        run_eval(
            agent=agent,
            test_number=number,
            title=evaluation["title"],
            question=evaluation["question"],
            expected=evaluation["expected"],
        )

    print("\n" + "=" * 70)
    print("Evaluation suite completed.")
    print("=" * 70)


if __name__ == "__main__":
    main()