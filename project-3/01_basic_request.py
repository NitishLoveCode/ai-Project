import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv('OPEN_AI_API_KEY')
)

MODAL = os.getenv('OPEN_AI_MODEL')

response  = client.responses.create(
    model=MODAL,
    input="How to become billinor",
    max_output_tokens=300
)

print("Answer:", response.output_text)
print("Response ID:", response.id)
print("Model:", response.model)
print("Status:", response.status)
print("Usage:", response.usage)

# Inspect the complete response
# print(response.model_dump_json(indent=2))