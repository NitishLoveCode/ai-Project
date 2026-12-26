import os
from openai import OpenAI
from dotenv import load_dotenv



load_dotenv()

client = OpenAI(
    api_key=os.getenv('OPEN_AI_API_KEY')
)


question = input("Enter your query: ")

response = client.responses.create(
    model= 'gpt-4o-mini',
    input=question,
    max_output_tokens=300
)


print(response.output_text)