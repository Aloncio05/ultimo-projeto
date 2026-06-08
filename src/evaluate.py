import json
from pathlib import Path

from assistant import StudyAssistant


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    assistant = StudyAssistant(project_root / "data" / "knowledge_base.json")

    with (project_root / "data" / "evaluation_questions.json").open(
        "r", encoding="utf-8"
    ) as file:
        questions = json.load(file)

    total = len(questions)
    hits = 0

    for item in questions:
        response = assistant.answer(item["question"])
        expected = item["expected_topic"]
        success = response.topic == expected
        hits += int(success)

        status = "OK" if success else "FALHOU"
        print(f"[{status}] {item['question']}")
        print(f"Esperado: {expected}")
        print(f"Obtido:   {response.topic}")
        print()

    accuracy = hits / total if total else 0
    print(f"Acuracia simples: {hits}/{total} ({accuracy:.0%})")


if __name__ == "__main__":
    main()
