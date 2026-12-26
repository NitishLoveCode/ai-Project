import json
import os
import dotenv
from openai import OpenAI


dotenv.load_dotenv()




class ChatBot:

    def __init__(self):
        self.llm = OpenAI(
        api_key=os.getenv('OPEN_AI_API_KEY')
        )

    def read_memory(self):

        try:
            with open('memory.json', 'r',  encoding="utf-8") as f:
                return json.load(f)
            
        except (FileNotFoundError, json.JSONDecodeError):
            return []

        

    def write_memory(self, content):
       with open("memory.json", "w", encoding="utf-8") as f:
            json.dump(content, f, indent=4, ensure_ascii=False)

    def bot(self, message):

        memory = self.read_memory()
        memory.append({
            "role": "user",
            "content": message
        })


        llm_response = self.llm.chat.completions.create(
            model='gpt-4o-mini',
            messages=[
                {
                    'role': 'system',
                    'content': 'You are a helpful assistant.'
                }
            ] + memory
        )

        response = llm_response.choices[0].message.content

        memory.append({
            "role": "assistant",
            "content": response
        })

        self.write_memory(memory)

        return response


    def chat(self):
        while True:
            user_query = input("Type your query: ")
            if user_query.strip().lower() == 'q':
                break

            response = self.bot(user_query)
            print("Assistent: " + response)
            

    



        
def main():
   "from here calling chat bot class"
   chatbot = ChatBot()
   chatbot.chat()


if __name__ == '__main__':
    main()  