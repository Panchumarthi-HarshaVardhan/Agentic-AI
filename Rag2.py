import os
from dotenv import load_dotenv
from pypdf import PdfReader

from groq import Groq

from langchain.schema import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma


# ---------------------------------
# Load Environment Variables
# ---------------------------------

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


# ---------------------------------
# Load PDFs
# ---------------------------------

def load_pdfs(pdf_folder):

    documents = []

    for filename in os.listdir(pdf_folder):

        if filename.endswith(".pdf"):

            file_path = os.path.join(pdf_folder, filename)

            reader = PdfReader(file_path)

            text = ""

            for page in reader.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

            documents.append(text)

    return documents


# ---------------------------------
# Chunk Documents
# ---------------------------------

def chunk_documents(texts):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = []

    for text in texts:

        split_chunks = splitter.split_text(text)

        chunks.extend(split_chunks)

    return chunks


# ---------------------------------
# Create Vector Store
# ---------------------------------

def create_vector_store(chunks):

    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    docs = [
        Document(page_content=chunk)
        for chunk in chunks
    ]

    vector_store = Chroma.from_documents(
        documents=docs,
        embedding=embedding_model,
        persist_directory="./chroma_db"
    )

    return vector_store


# ---------------------------------
# Retrieve Context
# ---------------------------------

def retrieve_context(vector_store, query, k=5):

    results = vector_store.similarity_search(
        query,
        k=k
    )

    context = "\n\n".join(
        [doc.page_content for doc in results]
    )

    return context


# ---------------------------------
# Generate Answer
# ---------------------------------

def generate_response(context, query):

    prompt = f"""
You are a helpful assistant.

Answer the question only using the provided context.

Context:
{context}

Question:
{query}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content


# ---------------------------------
# Main RAG Pipeline
# ---------------------------------

def main():

    pdf_folder = "Datapdf"

    print("Loading PDFs...")

    texts = load_pdfs(pdf_folder)

    print(f"Loaded {len(texts)} PDFs")

    print("Creating chunks...")

    chunks = chunk_documents(texts)

    print(f"Created {len(chunks)} chunks")

    print("Creating vector store...")

    vector_store = create_vector_store(chunks)

    print("RAG System Ready!\n")

    while True:

        query = input("Ask a question (type 'exit' to quit): ")

        if query.lower() == "exit":
            break

        context = retrieve_context(
            vector_store,
            query
        )

        answer = generate_response(
            context,
            query
        )

        print("\nAnswer:")
        print(answer)
        print("-" * 50)


if __name__ == "__main__":
    main()