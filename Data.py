# Embeddings text

# pip install sentence-transformers

from sentence_transformers import SentenceTransformer

#load the model
model = SentenceTransformer("all-MiniLM-L6-v2")

input_Txt = ["This si the input text, lets see if it embedds", "Hi there"]


# Embed the text

embeddings = model.encode(input_Txt)
print("Embedding the text ", embeddings.shape)
print(embeddings)


# pip install scikit-learn

from sklearn.metrics.pairwise import cosine_similarity

similarity_Data = cosine_similarity(
    [embeddings[0]],
    embeddings[1:]
    )

print("Similarity Scores : ", similarity_Data)

"""
1. Load text data from a file
2. Convert the text data to Tokenizer
3. Model training (Generate Embeddings) Vector Database
4. Vector stored in. database(MongDB, Postgres, Pinecone, Weaviate etc....)
5. Similarity search
"""

