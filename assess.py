import ollama
import chromadb

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="knowledge_base"
)

documents = [
    "Python is a high-level programming language.",
    "Artificial Intelligence enables machines to mimic human intelligence.",
    "Machine Learning is a subset of AI that learns from data.",
    "Deep Learning uses neural networks with many hidden layers."
]

for i, doc in enumerate(documents):

    embedding = ollama.embeddings(
        model="nomic-embed-text",
        prompt=doc
    )["embedding"]

    collection.add(
        ids=[str(i)],
        documents=[doc],
        embeddings=[embedding]
    )

print("Documents stored successfully!")


def retrieve_context(query, top_k=2):

    query_embedding = ollama.embeddings(
        model="nomic-embed-text",
        prompt=query
    )["embedding"]

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    context = "\n".join(results["documents"][0])

    return context

conversation = []

def ask_llama(user_query):

    context = retrieve_context(user_query)

    print("\nRetrieved Context:")
    print(context)

    system_prompt = f"""
Use the following context to answer the question.

Context:
{context}

Answer only using the context if possible.
"""

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    messages.extend(conversation)

    messages.append(
        {
            "role": "user",
            "content": user_query
        }
    )

    response = ""

    stream = ollama.chat(
        model="llama3.2",
        messages=messages,
        stream=True
    )

    print("\nAssistant: ", end="")

    for chunk in stream:
        content = chunk["message"]["content"]
        response += content
        print(content, end="", flush=True)

    conversation.append(
        {
            "role": "user",
            "content": user_query
        }
    )

    conversation.append(
        {
            "role": "assistant",
            "content": response
        }
    )

    return response

while True:

    query = input("\n\nYou: ")

    if query.lower() in ["exit", "quit"]:
        break

    ask_llama(query)