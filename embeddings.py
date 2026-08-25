import hashlib, math
class EmbeddingService:
    """Deterministic local hash embeddings keep the starter runnable offline.
    Replace with sentence-transformers via EMBEDDING_MODEL in production."""
    dimensions = 256
    def embed(self, text: str) -> list[float]:
        vector = [0.0] * self.dimensions
        for token in text.lower().split():
            vector[int(hashlib.sha256(token.encode()).hexdigest(), 16) % self.dimensions] += 1
        norm = math.sqrt(sum(x*x for x in vector)) or 1.0
        return [x/norm for x in vector]
