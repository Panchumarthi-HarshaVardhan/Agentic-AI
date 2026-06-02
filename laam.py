from langchain.llms import ollama

class Lai:
    def __init__(self, model_name = "llama3.2"):
        self.model_name = model_name
    def generate_response(self, prompt):
        Convo = []
        Convo.append({
        'role': 'user',
        'content': prompt
        })

        response = ""

        stream = ollama.chat(
            model='HaI',
            messages=Convo,
            stream=True
        )

        for chunk in stream:
            content = chunk['message']['content']

            response += content

            print(content, end='', flush=True)

        Convo.append({
            'role': 'assistant',
            'content': response
        })

        return response
    
    prompt = input("Ask me anything... ")
    agent = Lai
    agent.generate_response(prompt)
