from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

class SemanticSimilarity:
    def __init__(self,model_name="all-MiniLM-L6-v2"):
        self.model=SentenceTransformer(model_name)
    def calculate_many(self,jd,resumes):
        texts=[jd]+[r["text"] for r in resumes]
        emb=self.model.encode(texts,normalize_embeddings=True,show_progress_bar=False)
        return [round(max(0,min(1,float(cosine_similarity([emb[0]],[e])[0][0])))*100,2) for e in emb[1:]]
