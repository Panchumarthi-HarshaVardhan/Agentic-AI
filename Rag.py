from dotenv import load_dotenv
load_dotenv()
import os
import PyPDF2
from sentence_transformers import SentenceTransformer
import faiss
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# 1. Loading files
def load_pdfs(pdf_folder):
    pdf_texts = []
    for filename in os.listdir(pdf_folder):
        if filename.endswith('.pdf'):
            with open(os.path.join(pdf_folder, filename), 'rb'):
                reader = PyPDF2.PdfReader(file) # file ?
                text=''
                for page in reader.pages:
                    text += page.extract_text()
                pdf_texts.append(text)
    return pdf_texts

# 2. Document Chunking
def chunk_text(text, chunk_size =500):
    return [text[i:i+chunk_size] for i in range(0, len(text))]

# 3. Embedding Creating
def create_Embeddings(chunks):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    embeddings= model.encode(chunks)
    return embeddings

# 4. Vector Store
def create_faiss_index(embeddings):
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    return index

# 5. ChromaDB Store
def create_chromadb_Store(chunks, embeddings):
    from langchain_core import Document
    from langchain_community.vectorstores import ChromaDB
    documents = [Document(page_content=chunk) for chunk in chunks]
    store = ChromaDB.from_documents(documents, embeddings)
    return store

# query processing

def process_query(query):
    model = SentenceTransformer('all-MiniLM-L6-v2')
    query_embeddings = model.encode([query])
    return query_embeddings

# Semantic Search

def similarity_search(index, query_embeddings, top_k =5):
    distances, indices = index.search(query_embeddings, top_k)
    return indices[0]

def retrieve_generate_response(store, query):
    query_embeddings = process_query(query)
    results = store.similarity_search(query_embeddings, top_k=5)
    context = ''.join([result.page_context for result in results])
    response = client.chat.completions.create(
        model = "llama-3.3-70b-versatile",
        messages = [
            {"role": "system", "content":"you are a helpful assistant"},
            {"role": "user", "content":context + "" + query}
        ]
    )
    return response.choices[0].message.content

def main():
    pdf_folder = "Datapdf"
    pdf_texts = load_pdfs(pdf_folder)
    all_chunks = []
    for text in pdf_texts:
        chunks = chunk_text(text)
        all_chunks.extend(chunks)
    embeddings = create_Embeddings(all_chunks)
    index = create_faiss_index(embeddings)
    store = create_chromadb_Store(all_chunks, embeddings)
    
    query  = " What is the main topic of the documents ? "
    response = retrieve_generate_response(store, query)
    print("Response : ", response)