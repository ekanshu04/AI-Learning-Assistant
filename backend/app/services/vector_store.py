import faiss
import numpy as np

class VectorStore:

    def __init__(self):
        self.index = None
        self.chunks = []

    def create_index(self,embeddings,chunks):
        embeddings = np.array(embeddings).astype("float32")
        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(embeddings)
        self.chunks = chunks

    def search(self,quesstion_embedding,k=3):
        quesstion_embedding = np.array([quesstion_embedding]).astype("float32")
        distances,indices = self.index.search(quesstion_embedding,k)

        results = []

        for index in indices[0]:
            results.append(self.chunks[index])

        return results    



