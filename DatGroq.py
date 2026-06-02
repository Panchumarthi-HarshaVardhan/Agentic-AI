from dotenv import load_dotenv
load_dotenv()
import os
from groq import Groq
from sentence_transformers import SentenceTransformer
import numpy as np
import faiss

# Initialize Groq
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Documents
TextDocs = [
    "Artificial Intelligence",
    "Machine Learning",
    "Deep Learning",
    "Data Structures and Algorithms"
]

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Generate embeddings
Doc_embeddings = model.encode(TextDocs)

# Create FAISS index
D = Doc_embeddings.shape[1]
index = faiss.IndexFlatL2(D)

# Add vectors
index.add(np.array(Doc_embeddings).astype('float32'))

# User Query
query = "How is AI useful in video generation?"

# Query embedding
query_embedding = model.encode([query]).astype('float32')

# Search
dists, ids = index.search(query_embedding, k=2)

# Retrieve Context
Context = ""

for inx in ids[0]:
    Context += TextDocs[inx] + "\n"

print("Retrieved Context:")
print(Context)

# User Prompt
prompt = input("Ask me something: ")

# LLM Call
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": Context
        },
        {
            "role": "user",
            "content": prompt
        }
    ]
)

print(response.choices[0].message.content)