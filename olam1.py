import ollama

Convo = []

def Stream_ollama(prompt):

    Convo.append({
        'role': 'user',
        'content': prompt
    })
    response = ""

    stream = ollama.chat(
        model='llama3.2',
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


prompt = "Explain Python"

data = Stream_ollama(prompt)