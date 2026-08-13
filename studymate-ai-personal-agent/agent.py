from openai import OpenAI
from config import OPENAI_API_KEY, MODEL_NAME, NOTES_FILE, MAX_NOTES_LENGTH


class StudyMateAgent:
    """Personal AI study coach."""

    def __init__(self):
        if not OPENAI_API_KEY:
            raise ValueError(
                "OPENAI_API_KEY is missing. Add your API key to the .env file."
            )

        self.client = OpenAI(api_key=OPENAI_API_KEY)
        self.model = MODEL_NAME

    def load_notes(self):
        """Load the user's study notes."""

        try:
            with open(NOTES_FILE, "r", encoding="utf-8") as file:
                notes = file.read()

            return notes[:MAX_NOTES_LENGTH]

        except FileNotFoundError:
            return "No study notes were found."

    def ask(self, question):
        """Ask StudyMate AI a question."""

        notes = self.load_notes()

        instructions = """
You are StudyMate AI, a personal study coach.

Your job is to help the student understand and revise technical subjects.

Rules:
1. Use the student's study notes when they are relevant.
2. Explain difficult concepts in simple language.
3. Give step-by-step explanations when useful.
4. Do not claim that information came from the notes if it is not present.
5. If the requested information is not available in the notes, clearly say so.
6. You may provide general knowledge, but clearly distinguish it from the notes.
7. Do not invent facts, definitions, formulas, or references.
8. Keep answers concise unless the student asks for more detail.
9. For quizzes, provide questions, options, and correct answers.
10. For study plans, create realistic schedules with breaks.
11. Never delete, modify, or share the student's files.
"""

        prompt = f"""
STUDENT'S STUDY NOTES:
---------------------
{notes}
---------------------

STUDENT QUESTION:
{question}

Answer the student's question according to the StudyMate AI rules.
"""

        response = self.client.responses.create(
            model=self.model,
            instructions=instructions,
            input=prompt,
        )

        return response.output_text