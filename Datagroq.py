from dotenv import load_dotenv
load_dotenv()
import os
from groq import Groq
from sentence_transformers import SentenceTransformer
import numpy as np
import faiss

#api = os.getenv("GROQ_API_KEY")

Client = Groq(api_key=os.environ.get("api"))

TextDocs = [
    "ai","ml","dl","dsa"
]
model = SentenceTransformer('all-MiniLM-L6-v2')

Doc_embeddings = model.encode(TextDocs)
D = Doc_embeddings.shape[1]
index = faiss.IndexFlatL2(D)
index.add(np.array(Doc_embeddings))

# Query
query = "How is AI is useful in video generation? "
query_embedding = model.encode([query])
dists, ids = index.search(np.array(query_embedding), k=2)

# Retrieved Doc

Context = ""

for inx in ids[0]:
    Context += TextDocs[inx] + "\n"
print("Context:\n", Context)



prompt = input("Ask me something...")
response = Client.chat.completions.create(
    model = "llama-3.3-70b-versatile",
    messages=[
            {
                "role" : "system",
                "content" : f"{Context}"
            },
            {
                "role":"user",
                "content":query
            }
        ]
    )
print(response)
