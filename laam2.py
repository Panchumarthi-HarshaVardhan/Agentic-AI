import ollama


class OllamaChatBot:

    def __init__(self, model_name="llama3.2"):
        self.model_name = model_name
        self.convo = []

    def stream_ollama(self, prompt):

        self.convo.append({
            'role': 'user',
            'content': prompt
        })

        response = ""

        stream = ollama.chat(
            model=self.model_name,
            messages=self.convo,
            stream=True
        )
        for chunk in stream:
            content = chunk['message']['content']
            response += content
            print(content, end='', flush=True)

        self.convo.append({
            'role': 'assistant',
            'content': response
        })
        return response

bot = OllamaChatBot()
inp = input("How can i help you ? ")
bot.stream_ollama(input)