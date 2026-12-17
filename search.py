"""TF-IDF based search over document chunks."""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class DocumentSearcher:
    """Indexes chunks with TF-IDF and returns the most similar ones for a query."""

    def __init__(self, chunks):
        self.chunks = chunks
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.matrix = self.vectorizer.fit_transform(chunk["text"] for chunk in chunks)

    def search(self, query, top_k=3):
        """Return up to `top_k` (chunk, score) tuples with a score above 0, best first."""
        if not self.chunks:
            return []
        query_vec = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vec, self.matrix).ravel()

        ranked = scores.argsort()[::-1][:top_k]
        return [(self.chunks[i], float(scores[i])) for i in ranked if scores[i] > 0]
