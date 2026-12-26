import os
from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()

client = OpenAI(
    api_key=os.getenv('OPEN_AI_API_KEY')
)

MODAL = os.getenv('OPEN_AI_MODEL')

def chat(prompt: str) -> str:
    response = client.responses.create(
        model=MODAL,
        input=prompt,
        max_output_tokens=300
    )

    return response.output_text


if __name__ == "__main__":
    question = input("You: ")
    answer = chat(question)

    print(answer)