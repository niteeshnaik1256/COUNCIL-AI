from app.agents.ollama_client import OllamaClient


def main():
    print("Connecting to Gemma 3:4B...")

    client = OllamaClient()

    response = client.generate_response(
        "Introduce yourself as an AI participant in Council AI."
    )

    print("\nGemma's Response:")
    print(response)


if __name__ == "__main__":
    main()