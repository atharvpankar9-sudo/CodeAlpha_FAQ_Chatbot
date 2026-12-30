import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class FAQBot:
    """Finds the closest FAQ using TF-IDF and cosine similarity."""

    def __init__(self, faq_path="faqs.json", threshold=0.18):
        path = Path(faq_path)
        self.faqs = json.loads(path.read_text(encoding="utf-8"))
        self.questions = [item["question"] for item in self.faqs]
        self.vectorizer = TfidfVectorizer(
            lowercase=True, stop_words="english", ngram_range=(1, 2)
        )
        self.matrix = self.vectorizer.fit_transform(self.questions)
        self.threshold = threshold

    def get_answer(self, user_question):
        if not user_question.strip():
            return "Please type a question.", 0.0
        query_vector = self.vectorizer.transform([user_question])
        scores = cosine_similarity(query_vector, self.matrix).flatten()
        best_index = int(scores.argmax())
        best_score = float(scores[best_index])

        if best_score < self.threshold:
            return (
                "Sorry, I could not find a close match in my FAQ knowledge base. "
                "Try asking about Python, installation, variables, loops, or functions.",
                best_score,
            )
        return self.faqs[best_index]["answer"], best_score
