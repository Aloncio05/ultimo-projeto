import json
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path


@dataclass
class AssistantResponse:
    topic: str
    answer: str
    confidence: float


class StudyAssistant:
    STOPWORDS = {
        "a",
        "ao",
        "as",
        "com",
        "da",
        "de",
        "do",
        "dos",
        "e",
        "em",
        "entre",
        "o",
        "os",
        "para",
        "por",
        "qual",
        "quando",
        "que",
        "serve",
        "uma",
        "um",
    }

    def __init__(self, knowledge_path: Path, minimum_score: int = 2):
        self.minimum_score = minimum_score
        self.knowledge_items = self._load_knowledge(knowledge_path)

    def answer(self, question: str) -> AssistantResponse:
        tokens = self._tokenize(question)
        if not tokens:
            return self._fallback()

        best_item = None
        best_score = 0

        for item in self.knowledge_items:
            searchable_text = " ".join([item["topic"], item["answer"]])
            item_tokens = set(self._tokenize(searchable_text))
            keyword_tokens = set(self._tokenize(" ".join(item["keywords"])))
            score = sum(1 for token in tokens if token in item_tokens)
            score += sum(2 for token in tokens if token in keyword_tokens)

            if score > best_score:
                best_item = item
                best_score = score

        if best_item is None or best_score < self.minimum_score:
            return self._fallback()

        confidence = min(best_score / max(len(set(tokens)), 1), 1.0)
        return AssistantResponse(
            topic=best_item["topic"],
            answer=best_item["answer"],
            confidence=round(confidence, 2),
        )

    def _fallback(self) -> AssistantResponse:
        return AssistantResponse(
            topic="Sem resposta suficiente",
            answer=(
                "Nao encontrei informacao suficiente na minha base de conhecimento "
                "para responder com seguranca. Tente reformular a pergunta ou adicione "
                "esse tema na base de conhecimento."
            ),
            confidence=0.0,
        )

    def _load_knowledge(self, path: Path) -> list[dict]:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)

    def _tokenize(self, text: str) -> list[str]:
        normalized = unicodedata.normalize("NFKD", text.lower())
        without_accents = "".join(
            char for char in normalized if not unicodedata.combining(char)
        )
        tokens = re.findall(r"[a-z0-9_]+", without_accents)
        return [token for token in tokens if token not in self.STOPWORDS]
