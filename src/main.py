from pathlib import Path

from assistant import StudyAssistant


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    knowledge_path = project_root / "data" / "knowledge_base.json"
    assistant = StudyAssistant(knowledge_path)

    print("Assistente Virtual IA - Guia de Estudos")
    print("Digite sua pergunta ou 'sair' para encerrar.\n")

    while True:
        question = input("Voce: ").strip()
        if question.lower() in {"sair", "exit", "quit"}:
            print("Assistente: Bons estudos!")
            break

        response = assistant.answer(question)
        print(f"Assistente: {response.answer}")
        print(f"Topico: {response.topic} | Confianca: {response.confidence}\n")


if __name__ == "__main__":
    main()
