import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv('OPEN_AI_API_KEY')
)

MODEL = os.getenv('OPEN_AI_MODEL')

message = []

SYSTEM_PROMPT = """
You are a helpful AI tutor.
Explain concepts in simple English.
Provide practical examples when necessary.
"""

def chat(question: str) -> str:

    user_message =  {
        'role' : "user",
        "content" : question
    }

    response = client.responses.create(
        model=MODEL,
        instructions=SYSTEM_PROMPT,
        input=question,
        max_output_tokens=300
    )


    answer = response.output_text

    message.append(user_message)

    message.append(
        {
            'role': 'assistant',
            'content': answer
        }
    )

    return answer


while True:

    question = input("You: ").strip()

    if question.lower() == "q":
        break

    if not question:
        continue

    answer = chat(question)

    print(f"AI: -> , {answer}\n")