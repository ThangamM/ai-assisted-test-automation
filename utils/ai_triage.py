import os

from google import genai

MODEL = "gemini-3.5-flash"

RULES = """You help a software tester understand why an automated UI test failed.
Use only the information below. Do not invent anything.
The test itself can be wrong: go through the steps and work out what the result should be,
before you decide whether the shop or the test made the mistake.
Answer in simple English, in exactly these five lines:

Category: one of [bug in the shop, problem in the test, slow page, not sure]
Reason: one or two sentences
Evidence: copy the part of the steps or the error that supports your answer
Next step: what the tester should check by hand
Fix: if the test is wrong, which line to change and how. If the shop is wrong, write: report the bug, do not change the test
"""


def explain_failure(steps: str, error: str) -> str:
    if "GEMINI_API_KEY" not in os.environ:
        return "No AI explanation: GEMINI_API_KEY is not set."
    try:
        client = genai.Client()
        question = f"{RULES}\nWhat the test did:\n{steps}\n\nError:\n{error}"
        answer = client.interactions.create(model=MODEL, input=question)
        return answer.output_text
    except Exception as problem:
        return f"No AI explanation: Gemini did not answer ({type(problem).__name__})."
