# pip install faiss-cpu
# pip install faiss-gpu

import faiss
import numpy as np

# Data dimensions
D = 64

# no of verctors
NVectors  = 10000

# Generate random vectors
np.random.seed(42)
xb = np.random.random((NVectors,D)).astype("float32")

#create a Faiss index

index = faiss.IndexFlatL2(D)

# add vectors to the index

index.add(xb)
print(f"Number of vectors in the index:  {index.ntotal}")

# query vector (Randomly generated)
QVector = np.random.random((1,D)).astype('float32')

# search for the 5 nearest neighbours 

k = 5
Dists, Ids = index.search(QVector, k)

print(f"Distance : {Dists}")
print(f"Indices : {Ids}")