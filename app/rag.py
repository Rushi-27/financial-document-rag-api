from sentence_transformers import SentenceTransformer
import faiss as fs
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')

dimension = 384
index = fs.IndexFlatL2(dimension)

documents=[]

def index_document(text):

    chunks = text.split("\n")

    embeddings = model.encode(chunks)

    index.add(np.array(embeddings))

    documents.extend(chunks)

    
def search(query):

    query_embedding = model.encode([query])

    D, I = index.search(query_embedding, k=5)

    results = [documents[i] for i in I[0]]

    return results

