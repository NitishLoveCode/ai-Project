import os
from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()

client = OpenAI(
    api_key=os.getenv('OPEN_AI_API_KEY')
)

MODAL = os.getenv('OPEN_AI_MODEL')

def chat(
        prompt: str,
        instructions: str = 'you are a helpfull assistent'
        ) -> str:
    response = client.responses.create(
        model=MODAL,
        instructions=instructions, # This is instruction that you can add additionaly
        input=prompt,
        max_output_tokens=300
    )

    return response.output_text



while True:

    question = input("You: ").strip()
    if question == 'q':
        print("Goodbye!")
        break
    response = chat(question)
    print(response)