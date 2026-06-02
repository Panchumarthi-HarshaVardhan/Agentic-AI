from dotenv import load_dotenv
load_dotenv()
# pip install chromadb

import chromadb

from groq import Groq

import os

client = Groq(
    api_key = os.getenv("GROQ_API_KEY")
)

clientdbs = chromadb.PersistentClient(path="./chroma_dbs")

collection = clientdbs.get_or_create_collection(name="mycollection")

# add the data into the collection

collection.add(
    documents="Python is a healthy language",
    ids=["1","2","3"],
)

query = "HOw is ai is used"

results = collection.query(
    query_texts=[query],
    n_results=2

)
print("Query Results : \n")
context = "\n".join(results['documents'][0])
print(context)


response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": context
        },
        {
            "role": "user",
            "content": query
        }
    ]
)

print(response.choices[0].message.content)

"""

write a python program to implement ollama ai model, is llama3.2 with help of stored the data into vector DB
(chromadb), and embedding content and semantic search the user give the prompt the ai can respond the data.

"""