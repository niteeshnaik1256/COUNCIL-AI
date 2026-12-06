import ollama


class OllamaClient:

    def __init__(self, model="gemma3:4b"):
        self.model = model

    def generate_response(self, message):

        try:
            response = ollama.chat(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": message
                    }
                ]
            )

            return response["message"]["content"]

        except Exception as error:
            return f"Ollama Error: {error}"