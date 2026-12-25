"""Offline retrieval chatbot. It can only use the local course knowledge JSON."""
from pathlib import Path
import json
import re

class CourseKnowledgeBase:
    def __init__(self, knowledge_file=None):
        if knowledge_file is None:
            knowledge_file = Path(__file__).resolve().parent.parent / "knowledge" / "course_knowledge.json"
        self.knowledge_file = Path(knowledge_file)
        self.documents = json.loads(self.knowledge_file.read_text(encoding="utf-8"))

    def _tokens(self, text):
        stop_words = {"what", "is", "are", "the", "a", "an", "how", "does", "do", "i", "you", "it", "this", "that", "to", "of", "in", "for", "and", "on", "who", "won"}
        return {word for word in re.findall(r"[a-z0-9_]+", text.lower()) if word not in stop_words}

    def search(self, question, limit=2):
        question_words = self._tokens(question)
        if not question_words:
            return []
        scored = []
        for document in self.documents:
            searchable = " ".join([document["title"], document["keywords"].__str__(), document["content"]])
            doc_words = self._tokens(searchable)
            overlap = question_words & doc_words
            score = len(overlap) / max(len(question_words), 1)
            # Give a small boost when a specific keyword appears exactly.
            keyword_hits = sum(1 for word in document["keywords"] if word.lower() in question.lower())
            score += min(keyword_hits * 0.12, 0.36)
            if score >= 0.20:
                scored.append((score, document))
        scored.sort(key=lambda item: item[0], reverse=True)
        return [item[1] for item in scored[:limit]]

    def answer(self, question):
        matches = self.search(question)
        if not matches:
            return {
                "answer": "I couldn't find that in the course and project files included in this repository. I am restricted to this local knowledge base, so I won't guess. Try asking about Python basics, functions, lists and dictionaries, classes, Pandas, strings, APIs, the earthquake dataset, or the project files.",
                "sources": []
            }
        paragraphs = []
        for document in matches:
            paragraphs.append(f"**{document['title']}**\n\n{document['content']}")
        return {"answer": "\n\n---\n\n".join(paragraphs), "sources": [d["source"] for d in matches]}
